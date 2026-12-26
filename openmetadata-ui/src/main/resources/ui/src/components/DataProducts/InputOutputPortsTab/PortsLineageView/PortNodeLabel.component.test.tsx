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

import { fireEvent, render, screen } from '@testing-library/react';
import { DataType, ModelType } from '../../../../generated/entity/data/table';
import { LineageNodeType } from '../../../../interface/lineage.interface';
import LineageNodeLabelV1 from '../../../Entity/EntityLineage/LineageNodeLabelV1';
import { SourceType } from '../../../SearchedData/SearchedData.interface';
import PortNode from './PortNode.component';
import { PortNodeProps } from './PortsLineageView.types';

jest.mock('reactflow', () => ({
  ...jest.requireActual('reactflow'),
  Handle: jest.fn().mockImplementation(() => null),
}));

jest.mock('../../../../hooks/useLineageStore', () => ({
  useLineageStore: jest.fn().mockReturnValue({ isDQEnabled: false }),
}));

const columns = [
  {
    name: 'order_id',
    dataType: DataType.Int,
    fullyQualifiedName: 'mysql.shop_db.shop.orders.order_id',
  },
  {
    name: 'amount',
    dataType: DataType.Int,
    fullyQualifiedName: 'mysql.shop_db.shop.orders.amount',
  },
];

const tablePort = {
  id: 'uuid-orders',
  name: 'orders',
  fullyQualifiedName: 'mysql.shop_db.shop.orders',
  entityType: 'table',
  serviceType: 'Mysql',
  service: {
    id: 'uuid-service',
    type: 'databaseService',
    name: 'mysql',
    fullyQualifiedName: 'mysql',
  },
  database: {
    id: 'uuid-database',
    type: 'database',
    name: 'shop_db',
    fullyQualifiedName: 'mysql.shop_db',
  },
  databaseSchema: {
    id: 'uuid-schema',
    type: 'databaseSchema',
    name: 'shop',
    fullyQualifiedName: 'mysql.shop_db.shop',
  },
  columns,
};

const renderPort = (
  overrides: Record<string, unknown> = {},
  isInputPort = true
) => {
  const port = { ...tablePort, ...overrides } as unknown as SourceType;

  return render(
    <PortNode
      {...({
        id: port.id,
        data: {
          label: 'orders',
          port,
          isInputPort,
          handleId: port.fullyQualifiedName,
          onPortClick: jest.fn(),
        },
      } as unknown as PortNodeProps)}
    />
  );
};

const getBreadcrumbNames = () =>
  Array.from(
    screen
      .getByTestId('lineage-breadcrumbs')
      .querySelectorAll('.lineage-breadcrumb-item')
  ).map((item) => item.textContent);

describe('PortNode label', () => {
  it('shows service, database and schema of an input port table', () => {
    renderPort({}, true);

    expect(getBreadcrumbNames()).toEqual(['mysql', 'shop_db', 'shop']);
  });

  it('shows service, database and schema of an output port table', () => {
    renderPort({}, false);

    expect(getBreadcrumbNames()).toEqual(['mysql', 'shop_db', 'shop']);
  });

  it('shows the dbt icon for a dbt model table port', () => {
    renderPort({
      dataModel: { modelType: ModelType.Dbt, resourceType: 'model', columns },
    });

    expect(screen.queryByTestId('dbt-icon')).toBeInTheDocument();
  });

  it('shows no dbt icon for a table port that is not a dbt model', () => {
    renderPort();

    expect(screen.queryByTestId('dbt-icon')).not.toBeInTheDocument();
  });

  it('shows no dbt icon for a dbt seed table port', () => {
    renderPort({
      dataModel: { modelType: ModelType.Dbt, resourceType: 'seed', columns },
    });

    expect(screen.queryByTestId('dbt-icon')).not.toBeInTheDocument();
  });

  it('shows the table badge and column count without column controls on a port', () => {
    const { container } = renderPort();

    expect(container).toHaveTextContent(/2\s*(label\.column|column)/i);
    expect(screen.getByText(/^(label\.table|table)$/i)).toBeInTheDocument();
    expect(
      screen.queryByTestId('lineage-filter-button')
    ).not.toBeInTheDocument();
    // The entity name is the only control a port node offers.
    expect(screen.getAllByRole('button')).toHaveLength(1);
    expect(screen.getByRole('button')).toHaveTextContent('orders');
  });
});

describe('Lineage node label column controls', () => {
  it('keeps the column expand and filter buttons working on a regular lineage node', () => {
    const toggleColumnsList = jest.fn();
    const toggleFilter = jest.fn();

    render(
      <LineageNodeLabelV1
        node={tablePort as unknown as LineageNodeType}
        toggleColumnsList={toggleColumnsList}
        toggleOnlyShowColumnsWithLineageFilterActive={toggleFilter}
      />
    );

    fireEvent.click(screen.getByTestId('children-info-dropdown-btn'));

    expect(toggleColumnsList).toHaveBeenCalledTimes(1);
    expect(toggleFilter).not.toHaveBeenCalled();

    fireEvent.click(screen.getByTestId('lineage-filter-button'));

    expect(toggleFilter).toHaveBeenCalledTimes(1);
  });
});
