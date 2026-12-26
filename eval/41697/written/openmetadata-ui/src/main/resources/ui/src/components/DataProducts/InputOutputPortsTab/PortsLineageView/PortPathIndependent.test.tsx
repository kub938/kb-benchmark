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

// The real node label runs here: a port has to look like the same asset does in
// the ordinary lineage, whichever of the two components makes that happen.
import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { ModelType } from '../../../../generated/entity/data/table';
import { LineageNodeType } from '../../../../interface/lineage.interface';
import LineageNodeLabelV1 from '../../../Entity/EntityLineage/LineageNodeLabelV1';
import PortNode from './PortNode.component';
import { PortNodeProps } from './PortsLineageView.types';

jest.mock('reactflow', () => ({
  Handle: () => null,
  Position: { Left: 'left', Right: 'right' },
}));
jest.mock('../../../../rest/testAPI', () => ({
  getTestCaseExecutionSummary: jest.fn().mockResolvedValue({}),
}));

const ref = (type: string, fqn: string) => ({
  id: fqn,
  type,
  name: fqn.split('.').pop(),
  fullyQualifiedName: fqn,
});

const TABLE = {
  id: 'table-1',
  name: 'customers',
  fullyQualifiedName: 'mysql.shop_db.shop.customers',
  entityType: 'table',
  serviceType: 'Mysql',
  service: ref('databaseService', 'mysql'),
  database: ref('database', 'mysql.shop_db'),
  databaseSchema: ref('databaseSchema', 'mysql.shop_db.shop'),
  columns: [],
};
const TOPIC = {
  id: 'topic-1',
  name: 'events',
  fullyQualifiedName: 'kafka.events',
  entityType: 'topic',
  serviceType: 'Kafka',
  service: ref('messagingService', 'kafka'),
};
const DBT_TABLE = {
  ...TABLE,
  id: 'table-2',
  dataModel: { modelType: ModelType.Dbt, resourceType: 'model', columns: [] },
};

const renderPort = (port: object, isInputPort: boolean) =>
  render(
    <MemoryRouter>
      <PortNode
        {...({
          id: 'node',
          data: { label: 'port', port, isInputPort, handleId: 'handle' },
        } as unknown as PortNodeProps)}
      />
    </MemoryRouter>
  );

const path = (container: HTMLElement) =>
  Array.from(container.querySelectorAll('.lineage-breadcrumb-item')).map(
    (item) => item.textContent
  );

describe('path of a port in the ports view', () => {
  it.each([true, false])(
    'shows the service, database and schema of a table (input port: %s)',
    (isInputPort) => {
      const { container } = renderPort(TABLE, isInputPort);

      expect(path(container)).toEqual(['mysql', 'shop_db', 'shop']);
    }
  );

  it('shows the dbt mark of a dbt table', () => {
    renderPort(DBT_TABLE, true);

    expect(screen.getByTestId('dbt-icon')).toBeInTheDocument();
  });

  it.each([
    ['table', TABLE],
    ['dbt table', DBT_TABLE],
    ['topic', TOPIC],
  ])('looks like the ordinary lineage for a %s', (_name, asset) => {
    const port = renderPort(asset, true);
    const portLabel = port.container.querySelector('.entity-label-container');
    const portPath = path(port.container);
    const portText = portLabel?.textContent;
    port.unmount();
    const { container } = render(
      <MemoryRouter>
        <LineageNodeLabelV1 node={asset as unknown as LineageNodeType} />
      </MemoryRouter>
    );

    expect(portPath).toEqual(path(container));
    expect(portText).toBe(
      container.querySelector('.entity-label-container')?.textContent
    );
  });
});
