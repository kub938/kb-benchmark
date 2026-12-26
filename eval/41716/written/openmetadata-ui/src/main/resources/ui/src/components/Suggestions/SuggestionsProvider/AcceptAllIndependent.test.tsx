/*
 *  Copyright 2026 Collate.
 *  Licensed under the Apache License, Version 2.0 (the "License");
 *  you may not use this file except in compliance with the License.
 *  You may obtain a copy of the License at
 *  http://www.apache.org/licenses/LICENSE-2.0
 *  Unless required by applicable law or agreed to in writing, software
 *  distributed under the License is distributed on an "AS IS" BASIS,
 *  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 *  See the License for the specific language governing permissions and
 *  limitations under the License.
 */

// The provider, the suggestions API and the tasks API run together here over a
// small task server, so any way of walking the open suggestions is accepted.
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { SuggestionAction } from '../../../enums/Suggestion.enum';
import { mockEntityPermissions } from '../../../pages/DatabaseSchemaPage/mocks/DatabaseSchemaPage.mock';
import { approveRejectAllSuggestions } from '../../../rest/suggestionsAPI';
import { SuggestionType } from '../../../types/taskSuggestion';
import SuggestionsProvider, {
  useSuggestionsContext,
} from './SuggestionsProvider';

const FQN = 'svc.db.sch.orders';
const mockGet = jest.fn();
const mockPost = jest.fn();

jest.mock('../../../rest/axiosClient', () => ({
  __esModule: true,
  default: {
    get: (...args: unknown[]) => mockGet(...args),
    post: (...args: unknown[]) => mockPost(...args),
  },
}));
jest.mock('../../../hooks/useFqn', () => ({
  useFqn: () => ({ fqn: 'svc.db.sch.orders', entityFqn: 'svc.db.sch.orders' }),
}));
jest.mock('../../../utils/useRequiredParams', () => ({
  useRequiredParams: () => ({ entityType: 'table' }),
}));
const mockPublish = jest.fn();
jest.mock('../../../hooks/usePubSub', () => ({ usePub: () => mockPublish }));
const mockPermissionContext = { permissions: mockEntityPermissions };
jest.mock('../../../context/PermissionProvider/PermissionProvider', () => ({
  usePermissionProvider: () => mockPermissionContext,
}));

interface StoredTask {
  id: string;
  user: string;
  type: 'Description' | 'Tag';
}

let open: StoredTask[];
let resolved: string[];
let refused: Set<string>;

const suggestions = (
  count: number,
  user: string,
  type: (index: number) => StoredTask['type'] = () => 'Description'
): StoredTask[] =>
  Array.from({ length: count }, (_, i) => ({
    id: `${user}-${String(i).padStart(4, '0')}`,
    user,
    type: type(i),
  }));

const toTask = ({ id, user, type }: StoredTask) => ({
  id,
  about: { type: 'table', fullyQualifiedName: FQN },
  payload: {
    fieldPath: `columns.c_${id}.${type === 'Tag' ? 'tags' : 'description'}`,
    suggestionType: type,
    ...(type === 'Tag'
      ? { suggestedValue: '[{"tagFQN":"PII.Sensitive"}]' }
      : { newDescription: `text of ${id}` }),
  },
  status: 'Open',
  createdBy: { id: user, name: user, type: 'user' },
});

// GET /tasks: filters, then a page after the cursor, as the server does.
const list = (params: Record<string, string | number | undefined>) => {
  const matching = open
    .filter((task) => !params.createdById || task.user === params.createdById)
    .filter(
      (task) =>
        !params.suggestionType ||
        String(params.suggestionType).split(',').includes(task.type)
    )
    .sort((a, b) => a.id.localeCompare(b.id));
  const rest = matching.filter((task) => !params.after || task.id > params.after);
  const page = rest.slice(0, Number(params.limit ?? 10));

  return {
    data: page.map(toTask),
    paging: {
      total: matching.length,
      ...(rest.length > page.length ? { after: page[page.length - 1].id } : {}),
    },
  };
};

const Panel = () => {
  const context = useSuggestionsContext();

  return (
    <>
      <button
        onClick={() =>
          context.onUpdateActiveUser({ id: 'ann', name: 'ann', type: 'user' })
        }>
        pick ann
      </button>
      <button
        onClick={() =>
          context.acceptRejectAllSuggestions(SuggestionAction.Accept)
        }>
        accept all
      </button>
      <button
        onClick={() =>
          context.acceptRejectAllSuggestions(SuggestionAction.Reject)
        }>
        reject all
      </button>
      <ul data-testid="shown">
        {context.suggestions.map(({ id }) => (
          <li key={id}>{id}</li>
        ))}
      </ul>
    </>
  );
};

const shown = () =>
  Array.from(screen.getByTestId('shown').children).map((li) => li.textContent);

const run = async (action: 'accept all' | 'reject all') => {
  render(
    <QueryClientProvider client={new QueryClient()}>
      <SuggestionsProvider>
        <Panel />
      </SuggestionsProvider>
    </QueryClientProvider>
  );
  await waitFor(() => expect(shown().length).toBeGreaterThan(0));
  fireEvent.click(screen.getByText('pick ann'));
  fireEvent.click(screen.getByText(action));
};

const LONG = { timeout: 15000 };
jest.setTimeout(40000);

describe('accepting or rejecting every suggestion of a user', () => {
  beforeEach(() => {
    resolved = [];
    refused = new Set();
    mockGet.mockImplementation(
      async (_url: string, config?: { params?: Record<string, string> }) => ({
        data: list(config?.params ?? {}),
      })
    );
    mockPost.mockImplementation(async (url: string) => {
      const id = /^\/tasks\/([^/]+)\/resolve$/.exec(url)?.[1] ?? '';
      if (refused.has(id)) {
        throw new Error('409 Conflict');
      }
      open = open.filter((task) => task.id !== id);
      resolved.push(id);

      return { data: {} };
    });
  });

  it.each(['accept all', 'reject all'] as const)(
    '%s handles more than a hundred open suggestions',
    async (action) => {
      open = [...suggestions(130, 'ann'), ...suggestions(2, 'bob')];
      await run(action);

      await waitFor(() => expect(resolved).toHaveLength(130), LONG);

      expect(new Set(resolved).size).toBe(130);
      expect(open.map(({ user }) => user)).toEqual(['bob', 'bob']);
    }
  );

  it('handles several hundred', async () => {
    open = suggestions(350, 'ann');
    await run('accept all');

    await waitFor(() => expect(resolved).toHaveLength(350), LONG);
  });

  it('keeps a suggestion that could not be handled on the screen', async () => {
    open = [...suggestions(3, 'ann'), ...suggestions(2, 'bob')];
    refused = new Set(['ann-0001']);
    await run('accept all');

    await waitFor(
      () => expect([...resolved].sort()).toEqual(['ann-0000', 'ann-0002']),
      LONG
    );
    await waitFor(
      () => expect(shown().sort()).toEqual(['ann-0001', 'bob-0000', 'bob-0001']),
      LONG
    );
  });

  it('handles only the chosen kind, however many of the other kind there are', async () => {
    open = suggestions(240, 'ann', (i) => (i % 2 ? 'Description' : 'Tag'));
    await approveRejectAllSuggestions(
      'ann',
      FQN,
      SuggestionType.SuggestDescription,
      SuggestionAction.Accept
    );

    expect(resolved).toHaveLength(120);
    expect(open.every(({ type }) => type === 'Tag')).toBe(true);
  });
});
