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
import { useQueryClient } from '@tanstack/react-query';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { SuggestionAction } from '../../../enums/Suggestion.enum';
import APIClient from '../../../rest/axiosClient';
import { approveRejectAllSuggestions } from '../../../rest/suggestionsAPI';
import {
  TaskEntityStatus,
  TaskResolutionType,
} from '../../../rest/tasksAPI';
import { SuggestionType } from '../../../types/taskSuggestion';
import { showErrorToast } from '../../../utils/ToastUtils';
import SuggestionsProvider, {
  useSuggestionsContext,
} from './SuggestionsProvider';

jest.mock('../../../rest/axiosClient', () => ({
  __esModule: true,
  default: { get: jest.fn(), post: jest.fn() },
}));

jest.mock('@tanstack/react-query', () => {
  const queryClient = { invalidateQueries: jest.fn() };

  return {
    ...jest.requireActual('@tanstack/react-query'),
    useQueryClient: () => queryClient,
  };
});

jest.mock('../../../hooks/useFqn', () => ({
  useFqn: jest.fn().mockReturnValue({ fqn: 'mockFQN', entityFqn: 'mockFQN' }),
}));

jest.mock('../../../utils/useRequiredParams', () => ({
  useRequiredParams: jest.fn().mockReturnValue({ entityType: 'table' }),
}));

jest.mock('../../../hooks/usePubSub', () => ({
  usePub: jest.fn().mockReturnValue(jest.fn()),
}));

jest.mock('../../../context/PermissionProvider/PermissionProvider', () => {
  const permissions = { table: { ViewAll: true } };

  return { usePermissionProvider: () => ({ permissions }) };
});

jest.mock('../../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
}));

interface FakeTask {
  id: string;
  userId: string;
  type: 'Description' | 'Tag';
  hidden?: boolean;
}

const SERVER_PAGE_SIZE = 100;

const makeTasks = (
  prefix: string,
  count: number,
  type: FakeTask['type'],
  extra: Partial<FakeTask> = {}
): FakeTask[] =>
  Array.from({ length: count }, (_, index) => ({
    id: `${prefix}-${index}`,
    userId: 'user-1',
    type,
    ...extra,
  }));

const toServerTask = ({ id, userId, type }: FakeTask) => ({
  id,
  about: { type: 'table', fullyQualifiedName: 'mockFQN' },
  payload: {
    fieldPath: `columns.${id}.${type === 'Tag' ? 'tags' : 'description'}`,
    suggestionType: type,
    suggestedValue: type === 'Tag' ? '[{"tagFQN":"PII.Sensitive"}]' : id,
  },
  status: TaskEntityStatus.Open,
  createdBy: { id: userId, name: userId, type: 'user' },
});

// A `/tasks` endpoint with server side filters, a keyset cursor and resolve.
// `hidden` tasks are scanned into a page but dropped from its data, like the
// server's permission filter does.
const startFakeServer = (
  tasks: FakeTask[],
  {
    failResolve = [],
    failListType,
  }: { failResolve?: string[]; failListType?: FakeTask['type'] } = {}
) => {
  const resolved: { id: string; resolutionType: string }[] = [];

  (APIClient.get as jest.Mock).mockImplementation(async (_, { params }) => {
    if (
      failListType &&
      params.createdById &&
      params.suggestionType === failListType
    ) {
      throw new Error('list failed');
    }
    const types: string[] | undefined = params.suggestionType?.split(',');
    const matching = tasks
      .map((task, index) => ({ task, index }))
      .filter(
        ({ task }) =>
          !resolved.some(({ id }) => id === task.id) &&
          (!params.createdById || task.userId === params.createdById) &&
          (!types || types.includes(task.type))
      );
    const rest = matching.filter(
      ({ index }) => index > Number(params.after ?? -1)
    );
    const page = rest.slice(
      0,
      Math.min(params.limit ?? SERVER_PAGE_SIZE, SERVER_PAGE_SIZE)
    );

    return {
      data: {
        data: page
          .filter(({ task }) => !task.hidden)
          .map(({ task }) => toServerTask(task)),
        paging: {
          total: matching.filter(({ task }) => !task.hidden).length,
          after:
            rest.length > page.length
              ? String(page[page.length - 1].index)
              : undefined,
        },
      },
    };
  });

  (APIClient.post as jest.Mock).mockImplementation(
    async (url: string, body: { resolutionType: string }) => {
      const id = url.split('/')[2];
      if (failResolve.includes(id)) {
        throw new Error('409 Conflict');
      }
      resolved.push({ id, resolutionType: body.resolutionType });

      return { data: { id } };
    }
  );

  return resolved;
};

const TestComponent = () => {
  const { suggestions, onUpdateActiveUser, acceptRejectAllSuggestions } =
    useSuggestionsContext();

  return (
    <>
      <button
        onClick={() =>
          onUpdateActiveUser({ id: 'user-1', name: 'user-1', type: 'user' })
        }>
        Active User
      </button>
      <button
        onClick={() => acceptRejectAllSuggestions(SuggestionAction.Accept)}>
        Accept All
      </button>
      <div data-testid="ids">
        {suggestions
          .map((suggestion) => suggestion.id)
          .sort()
          .join(',')}
      </div>
    </>
  );
};

const listedIds = () => screen.getByTestId('ids').textContent;

const acceptAllForUser = async (initialIds: string) => {
  render(
    <SuggestionsProvider>
      <TestComponent />
    </SuggestionsProvider>
  );
  await waitFor(() => expect(listedIds()).toBe(initialIds));
  fireEvent.click(screen.getByText('Active User'));
  fireEvent.click(screen.getByText('Accept All'));
};

const MIXED_TASKS: FakeTask[] = [
  { id: 'other-1', userId: 'user-2', type: 'Description' },
  ...makeTasks('desc', 3, 'Description'),
  ...makeTasks('tag', 2, 'Tag'),
];

const ALL_MIXED_IDS = 'desc-0,desc-1,desc-2,other-1,tag-0,tag-1';

describe('accept all / reject all suggestions', () => {
  it('accepts all 250 suggestions across pages, including those after an empty page', async () => {
    const before = makeTasks('first', 100, 'Description');
    const hidden = makeTasks('hidden', 100, 'Description', { hidden: true });
    const after = makeTasks('later', 150, 'Description');
    const resolved = startFakeServer([...before, ...hidden, ...after]);

    await approveRejectAllSuggestions(
      'user-1',
      'mockFQN',
      SuggestionType.SuggestDescription,
      SuggestionAction.Accept
    );

    expect(resolved.map(({ id }) => id).sort()).toEqual(
      [...before, ...after].map(({ id }) => id).sort()
    );
    expect(
      new Set(resolved.map(({ resolutionType }) => resolutionType))
    ).toEqual(new Set([TaskResolutionType.Approved]));
  });

  it('rejects all 250 tag suggestions across three pages', async () => {
    const tasks = makeTasks('tag', 250, 'Tag');
    const resolved = startFakeServer(tasks);

    await approveRejectAllSuggestions(
      'user-1',
      'mockFQN',
      SuggestionType.SuggestTagLabel,
      SuggestionAction.Reject
    );

    expect(resolved.map(({ id }) => id).sort()).toEqual(
      tasks.map(({ id }) => id).sort()
    );
    expect(
      new Set(resolved.map(({ resolutionType }) => resolutionType))
    ).toEqual(new Set([TaskResolutionType.Rejected]));
  });

  it.each([
    ['Description', SuggestionType.SuggestDescription, ['desc-1', 'desc-2']],
    ['Tag', SuggestionType.SuggestTagLabel, ['tag-1', 'tag-2']],
  ])(
    'asks the server only for %s and skips other types in the response',
    async (serverType, suggestionType, expectedIds) => {
      (APIClient.get as jest.Mock).mockResolvedValue({
        data: {
          data: (
            [
              ['desc-1', 'Description'],
              ['tag-1', 'Tag'],
              ['desc-2', 'Description'],
              ['tag-2', 'Tag'],
            ] as const
          ).map(([id, type]) =>
            toServerTask({ id, type, userId: 'user-1' })
          ),
          paging: {},
        },
      });
      (APIClient.post as jest.Mock).mockResolvedValue({ data: {} });

      await approveRejectAllSuggestions(
        'user-1',
        'mockFQN',
        suggestionType,
        SuggestionAction.Accept
      );

      expect(
        (APIClient.get as jest.Mock).mock.calls.map(
          ([, config]) => config.params.suggestionType
        )
      ).toEqual([serverType]);
      expect(
        (APIClient.post as jest.Mock).mock.calls.map(([url]) => url)
      ).toEqual(expectedIds.map((id) => `/tasks/${id}/resolve`));
    }
  );

  it('removes only that user and refreshes the details without an error when all succeed', async () => {
    startFakeServer(MIXED_TASKS);

    await acceptAllForUser(ALL_MIXED_IDS);

    await waitFor(() => expect(listedIds()).toBe('other-1'));
    await waitFor(() =>
      expect(useQueryClient().invalidateQueries).toHaveBeenCalledWith({
        queryKey: ['table', 'mockFQN'],
      })
    );

    expect(showErrorToast).not.toHaveBeenCalled();
  });

  it('keeps the suggestion that failed listed, resolves the rest and shows an error', async () => {
    const resolved = startFakeServer(MIXED_TASKS, { failResolve: ['desc-1'] });

    await acceptAllForUser(ALL_MIXED_IDS);

    await waitFor(() => expect(showErrorToast).toHaveBeenCalled());
    await waitFor(() => expect(listedIds()).toBe('desc-1,other-1'));

    expect(resolved.map(({ id }) => id).sort()).toEqual([
      'desc-0',
      'desc-2',
      'tag-0',
      'tag-1',
    ]);
  });

  it('processes tags and keeps descriptions listed when the description list request fails', async () => {
    const resolved = startFakeServer(MIXED_TASKS, {
      failListType: 'Description',
    });

    await acceptAllForUser(ALL_MIXED_IDS);

    await waitFor(() => expect(showErrorToast).toHaveBeenCalled());
    await waitFor(() =>
      expect(listedIds()).toBe('desc-0,desc-1,desc-2,other-1')
    );

    expect(resolved.map(({ id }) => id).sort()).toEqual(['tag-0', 'tag-1']);
  });
});
