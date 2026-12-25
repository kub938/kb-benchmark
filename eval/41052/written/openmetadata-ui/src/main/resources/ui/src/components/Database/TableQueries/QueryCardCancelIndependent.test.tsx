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

// The card and its "Query used in" picker run together here. Only the select
// list, the SQL editor and the card menu are replaced.
import { act, fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { Query } from '../../../generated/entity/data/query';
import { DEFAULT_ENTITY_PERMISSION } from '../../../utils/PermissionsUtils';
import QueryCard from './QueryCard';

const mockSelect = jest.fn();
const mockEditor = jest.fn();
const mockMenu = jest.fn();

jest.mock(
  '../../DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList',
  () => (props: Record<string, unknown>) => {
    mockSelect(props);

    return <div>select</div>;
  }
);
jest.mock(
  '../SchemaEditor/SchemaEditor',
  () => (props: Record<string, unknown>) => {
    mockEditor(props);

    return <div>editor</div>;
  }
);
jest.mock(
  './QueryCardExtraOption/QueryCardExtraOption.component',
  () => (props: Record<string, unknown>) => {
    mockMenu(props);

    return <div>menu</div>;
  }
);

const table = (name: string) => ({
  id: `${name}-id`,
  type: 'table',
  name,
  fullyQualifiedName: `svc.db.schema.${name}`,
});
const option = (name: string) => ({
  value: table(name).fullyQualifiedName,
  displayName: name,
  reference: table(name),
});
const query = {
  id: 'query-id',
  name: 'query',
  query: 'SELECT 1',
  queryUsedIn: [table('orders'), table('customers')],
} as unknown as Query;
const saved = ['svc.db.schema.orders', 'svc.db.schema.customers'];

const lastProps = (mock: jest.Mock) => mock.mock.calls.slice(-1)[0][0];
const pickedNames = () =>
  (lastProps(mockSelect).value as { value: string }[]).map((o) => o.value);
const edit = () => act(async () => lastProps(mockMenu).onEditClick(true));
const pick = (...names: string[]) =>
  act(async () => lastProps(mockSelect).onChange(names.map(option)));
const click = (id: string) =>
  act(async () => {
    fireEvent.click(screen.getByTestId(id));
  });

describe('QueryCard "Query used in" edits', () => {
  const onQueryUpdate = jest.fn();
  const savedTables = () =>
    onQueryUpdate.mock.calls
      .slice(-1)[0][0]
      .queryUsedIn.map((t: { fullyQualifiedName: string }) => {
        return t.fullyQualifiedName;
      });

  beforeEach(() => {
    jest.clearAllMocks();
    onQueryUpdate.mockResolvedValue(undefined);
    render(
      <QueryCard
        afterDeleteAction={jest.fn()}
        isExpanded={false}
        permission={DEFAULT_ENTITY_PERMISSION}
        query={query}
        onQuerySelection={jest.fn()}
        onQueryUpdate={onQueryUpdate}
        onUpdateVote={jest.fn()}
      />,
      { wrapper: MemoryRouter }
    );
  });

  it('starts from the saved tables after a cancelled removal', async () => {
    await edit();
    await pick('orders');
    await click('cancel-query-btn');
    await edit();

    expect(pickedNames()).toEqual(saved);
  });

  it('keeps the links when only the SQL is saved after a cancel', async () => {
    await edit();
    await pick('orders');
    await click('cancel-query-btn');
    await edit();
    await act(async () => lastProps(mockEditor).onChange('SELECT 2'));
    await click('save-query-btn');

    expect(onQueryUpdate).toHaveBeenCalledTimes(1);
    expect(onQueryUpdate.mock.calls[0][0].query).toBe('SELECT 2');
    expect(savedTables()).toEqual(saved);
  });

  it('keeps the links after cancelling the removal of every table', async () => {
    await edit();
    await pick();
    await click('cancel-query-btn');
    await edit();

    expect(pickedNames()).toEqual(saved);

    await act(async () => lastProps(mockEditor).onChange('SELECT 3'));
    await click('save-query-btn');

    expect(savedTables()).toEqual(saved);
  });

  it('drops an added table through repeated cancels', async () => {
    for (const extra of ['payments', 'refunds']) {
      await edit();
      await pick('orders', 'customers', extra);
      await click('cancel-query-btn');
    }
    await edit();

    expect(pickedNames()).toEqual(saved);
  });

  it('saves the picks that were not cancelled', async () => {
    await edit();
    await pick('orders');
    await click('cancel-query-btn');
    await edit();
    await pick('customers', 'payments');
    await click('save-query-btn');

    expect(savedTables()).toEqual([
      'svc.db.schema.customers',
      'svc.db.schema.payments',
    ]);
  });
});
