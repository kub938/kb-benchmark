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

import { act, fireEvent, render, screen } from '@testing-library/react';
import { applyPatch, Operation } from 'fast-json-patch';
import { MemoryRouter } from 'react-router-dom';
import { DataAssetOption } from '../../components/DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList.interface';
import { Query } from '../../generated/entity/data/query';
import { getQueryById, patchQueries } from '../../rest/queryAPI';
import QueryPage from './QueryPage.component';

jest.mock('../../utils/useRequiredParams', () => ({
  useRequiredParams: () => ({ queryId: 'query-id' }),
}));

jest.mock('../../hooks/useFqn', () => ({
  useFqn: () => ({ fqn: 'service.db.schema.orders' }),
}));

jest.mock('../../hooks/useEntityPermissions/useEntityPermissions', () => ({
  useEntityPermissions: () => ({
    permissions: { ViewAll: true, EditAll: true },
    isLoading: false,
    error: null,
    hasViewAccess: true,
    canViewQueries: true,
  }),
}));

jest.mock('../../components/PageLayoutV1/PageLayoutV1', () => {
  return ({ children }: { children: React.ReactNode }) => <div>{children}</div>;
});

jest.mock(
  '../../components/common/TitleBreadcrumb/TitleBreadcrumb.component',
  () => {
    return () => <div>TitleBreadcrumb</div>;
  }
);

jest.mock('../../components/common/Loader/Loader', () => {
  return () => <div>Loader</div>;
});

jest.mock('../../components/Database/SchemaEditor/SchemaEditor', () => {
  return ({
    value,
    onChange,
  }: {
    value: string;
    onChange: (value: string) => void;
  }) => (
    <textarea
      data-testid="sql-editor"
      defaultValue={value}
      onChange={(event) => onChange(event.target.value)}
    />
  );
});

jest.mock(
  '../../components/Database/TableQueries/QueryCardExtraOption/QueryCardExtraOption.component',
  () => {
    return ({ onEditClick }: { onEditClick: (value: boolean) => void }) => (
      <button data-testid="edit-query" onClick={() => onEditClick(true)}>
        edit
      </button>
    );
  }
);

jest.mock(
  '../../components/DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList',
  () =>
    ({
      value,
      onChange,
    }: {
      value: DataAssetOption[];
      onChange: (value: DataAssetOption[]) => void;
    }) =>
      (
        <ul>
          {value.map((option) => (
            <li key={option.value}>
              <span data-testid="picked-table">{option.displayName}</span>
              <button
                type="button"
                onClick={() =>
                  onChange(value.filter((item) => item.value !== option.value))
                }>
                {`remove ${option.displayName}`}
              </button>
            </li>
          ))}
        </ul>
      )
);

jest.mock('../../rest/queryAPI', () => ({
  getQueryById: jest.fn(),
  patchQueries: jest.fn(),
  updateQueryVote: jest.fn(),
}));

jest.mock('../../rest/tableAPI', () => ({
  getTableDetailsByFQN: jest
    .fn()
    .mockImplementation(() =>
      Promise.resolve(
        jest.requireActual('../../mocks/TableData.mock').MOCK_TABLE
      )
    ),
}));

const savedTables = [
  {
    id: 'orders-id',
    type: 'table',
    name: 'orders',
    fullyQualifiedName: 'service.db.schema.orders',
  },
  {
    id: 'customers-id',
    type: 'table',
    name: 'customers',
    fullyQualifiedName: 'service.db.schema.customers',
  },
];

let serverQuery: Query;

const copy = <T,>(value: T): T => JSON.parse(JSON.stringify(value));

const click = async (element: HTMLElement) => {
  await act(async () => {
    fireEvent.click(element);
  });
};

const startEdit = () => click(screen.getByTestId('edit-query'));
const save = () => click(screen.getByTestId('save-query-btn'));
const removeCustomers = () =>
  click(screen.getByRole('button', { name: 'remove customers' }));

const pickedTables = () =>
  screen.queryAllByTestId('picked-table').map((item) => item.textContent);

const renderPage = async () => {
  await act(async () => {
    render(<QueryPage />, { wrapper: MemoryRouter });
  });
  await screen.findByTestId('sql-editor');
};

describe('QueryPage "Query used in" saving', () => {
  beforeEach(() => {
    serverQuery = copy({
      id: 'query-id',
      query: 'SELECT 1',
      queryUsedIn: savedTables,
    } as Query);

    (getQueryById as jest.Mock).mockImplementation(() =>
      Promise.resolve(copy(serverQuery))
    );
    (patchQueries as jest.Mock).mockImplementation(
      (_id: string, patch: Operation[]) => {
        serverQuery = applyPatch(serverQuery, copy(patch), false, false)
          .newDocument;

        return Promise.resolve(copy(serverQuery));
      }
    );
  });

  it('shows the saved table list in read and edit mode after saving', async () => {
    await renderPage();

    await startEdit();
    await removeCustomers();
    await save();

    expect(screen.getByRole('link', { name: 'orders' })).toBeInTheDocument();
    expect(
      screen.queryByRole('link', { name: 'customers' })
    ).not.toBeInTheDocument();

    await startEdit();

    expect(pickedTables()).toEqual(['orders']);
  });

  it('keeps the first saved table list when only the SQL is saved next', async () => {
    await renderPage();

    await startEdit();
    await removeCustomers();
    await save();
    await startEdit();
    await act(async () => {
      fireEvent.change(screen.getByTestId('sql-editor'), {
        target: { value: 'SELECT 2' },
      });
    });
    await save();

    expect(serverQuery.query).toBe('SELECT 2');
    expect(serverQuery.queryUsedIn).toEqual([savedTables[0]]);
  });
});
