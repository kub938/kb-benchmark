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
import { MemoryRouter } from 'react-router-dom';
import { Query } from '../../../generated/entity/data/query';
import { DEFAULT_ENTITY_PERMISSION } from '../../../utils/PermissionsUtils';
import { DataAssetOption } from '../../DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList.interface';
import QueryCard from './QueryCard';

jest.mock('../SchemaEditor/SchemaEditor', () => {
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

jest.mock('./QueryCardExtraOption/QueryCardExtraOption.component', () => {
  return ({ onEditClick }: { onEditClick: (value: boolean) => void }) => (
    <button data-testid="edit-query" onClick={() => onEditClick(true)}>
      edit
    </button>
  );
});

jest.mock(
  '../../DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList',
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

const query = {
  id: 'query-id',
  query: 'SELECT 1',
  queryUsedIn: savedTables,
} as Query;

const onQueryUpdate = jest.fn();

const renderCard = () =>
  render(
    <QueryCard
      afterDeleteAction={jest.fn()}
      permission={DEFAULT_ENTITY_PERMISSION}
      query={query}
      onQueryUpdate={onQueryUpdate}
      onUpdateVote={jest.fn()}
    />,
    { wrapper: MemoryRouter }
  );

const click = async (element: HTMLElement) => {
  await act(async () => {
    fireEvent.click(element);
  });
};

const startEdit = () => click(screen.getByTestId('edit-query'));
const cancel = () => click(screen.getByTestId('cancel-query-btn'));
const save = () => click(screen.getByTestId('save-query-btn'));
const removeCustomers = () =>
  click(screen.getByRole('button', { name: 'remove customers' }));

const changeSql = async (value: string) => {
  const editor = await screen.findByTestId('sql-editor');

  await act(async () => {
    fireEvent.change(editor, { target: { value } });
  });
};

const pickedTables = () =>
  screen.queryAllByTestId('picked-table').map((item) => item.textContent);

describe('QueryCard "Query used in" editing', () => {
  beforeEach(() => {
    onQueryUpdate.mockReset();
  });

  it('shows the saved tables when editing again after cancel', async () => {
    renderCard();

    await startEdit();
    await removeCustomers();

    expect(pickedTables()).toEqual(['orders']);

    await cancel();
    await startEdit();

    expect(pickedTables()).toEqual(['orders', 'customers']);
  });

  it('keeps the saved tables when only the SQL is saved after cancel', async () => {
    renderCard();

    await startEdit();
    await removeCustomers();
    await cancel();
    await startEdit();
    await changeSql('SELECT 2');
    await save();

    expect(onQueryUpdate).toHaveBeenCalledTimes(1);
    expect(onQueryUpdate.mock.calls[0][0].query).toBe('SELECT 2');
    expect(onQueryUpdate.mock.calls[0][0].queryUsedIn).toEqual(savedTables);
  });

  it('sends no update when nothing is changed after cancel', async () => {
    renderCard();

    await startEdit();
    await removeCustomers();
    await cancel();
    await startEdit();
    await save();

    expect(onQueryUpdate).not.toHaveBeenCalled();
  });

  it('saves the changed tables when the edit is not cancelled', async () => {
    renderCard();

    await startEdit();
    await removeCustomers();
    await save();

    expect(onQueryUpdate).toHaveBeenCalledTimes(1);
    expect(onQueryUpdate.mock.calls[0][0].queryUsedIn).toEqual([
      savedTables[0],
    ]);
  });
});
