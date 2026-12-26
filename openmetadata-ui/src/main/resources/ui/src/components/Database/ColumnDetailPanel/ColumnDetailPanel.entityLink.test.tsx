/*
 *  Copyright 2025 Collate.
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
import { fireEvent, render, waitFor } from '@testing-library/react';
import { EntityType } from '../../../enums/entity.enum';
import { Column } from '../../../generated/entity/data/table';
import { DataType } from '../../../generated/tests/testDefinition';
import { getListTestCaseBySearch, listTestCases } from '../../../rest/testAPI';
import { renderWithQueryClient } from '../../../test/unit/test-utils';
import DataQualityTab from '../../Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab';
import { ColumnDetailPanel } from './ColumnDetailPanel.component';

jest.mock('react-i18next', () => ({
  useTranslation: jest.fn().mockReturnValue({
    t: (key: string) => key,
  }),
}));

jest.mock('react-router-dom', () => ({
  ...jest.requireActual('react-router-dom'),
  useLocation: jest.fn().mockReturnValue({
    pathname: '/test',
    search: '',
    hash: '',
    state: null,
  }),
  useParams: jest.fn().mockReturnValue({}),
  useNavigate: jest.fn().mockReturnValue(jest.fn()),
}));

jest.mock('@openmetadata/ui-core-components', () => ({
  ...jest.requireActual('@openmetadata/ui-core-components'),
  Tooltip: ({ children }: React.PropsWithChildren) => children,
}));

jest.mock('../../common/DescriptionSection/DescriptionSection', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(() => <div />),
}));

jest.mock('../../common/TagsSection/TagsSection', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(() => <div />),
}));

jest.mock('../../common/GlossaryTermsSection/GlossaryTermsSection', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(() => <div />),
}));

jest.mock('./KeyProfileMetrics/KeyProfileMetrics.component', () => ({
  KeyProfileMetrics: jest.fn().mockImplementation(() => <div />),
}));

jest.mock('../../Entity/EntityRightPanel/EntityRightPanelVerticalNav', () => {
  const { EntityRightPanelTab } = jest.requireActual(
    '../../Entity/EntityRightPanel/EntityRightPanelVerticalNav.interface'
  );

  return {
    __esModule: true,
    default: jest.fn().mockImplementation(({ onTabChange }) => (
      <button
        data-testid="data-quality-tab"
        onClick={() => onTabChange(EntityRightPanelTab.DATA_QUALITY)}>
        Data Quality
      </button>
    )),
  };
});

jest.mock(
  '../../DataQuality/IncidentManager/Severity/Severity.component',
  () => ({
    __esModule: true,
    default: jest.fn().mockImplementation(() => <div />),
  })
);

jest.mock('../../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
  showSuccessToast: jest.fn(),
}));

jest.mock('../../../rest/tableAPI', () => ({
  updateTableColumn: jest.fn(),
  getColumnByFQN: jest.fn().mockResolvedValue({}),
}));

jest.mock('../../../rest/testAPI', () => ({
  listTestCases: jest.fn(),
  getListTestCaseBySearch: jest.fn(),
}));

jest.mock('../../../rest/incidentManagerAPI', () => ({
  getListTestCaseIncidentStatus: jest.fn().mockResolvedValue({ data: [] }),
}));

jest.mock('../../../rest/metadataTypeAPI', () => ({
  getTypeByFQN: jest.fn().mockResolvedValue({}),
}));

jest.mock('../../Customization/GenericProvider/GenericContext', () => {
  const context = { permissions: { ViewAll: true, ViewTests: true } };

  return { useGenericContext: jest.fn().mockReturnValue(context) };
});

const TABLE_FQN = 'my_service.my_db.my_schema.my_table';

const column: Column = {
  name: 'my_column',
  fullyQualifiedName: `${TABLE_FQN}.my_column`,
  dataType: DataType.String,
};

const nestedColumn: Column = {
  name: 'child',
  fullyQualifiedName: `${TABLE_FQN}.parent.child`,
  dataType: DataType.String,
};

const COLUMN_LINK = `<#E::table::${TABLE_FQN}::columns::my_column>`;
const NESTED_COLUMN_LINK = `<#E::table::${TABLE_FQN}::columns::parent.child>`;

const renderPanel = (panelColumn: Column) =>
  renderWithQueryClient(
    <ColumnDetailPanel
      isOpen
      allColumns={[panelColumn]}
      column={panelColumn}
      entityType={EntityType.TABLE}
      tableFqn={TABLE_FQN}
      onClose={jest.fn()}
    />
  );

const expectRequestedLink = async (api: unknown, entityLink: string) => {
  await waitFor(() => {
    expect(api).toHaveBeenLastCalledWith(
      expect.objectContaining({ entityLink })
    );
  });
};

describe('ColumnDetailPanel test case entityLink', () => {
  beforeEach(() => {
    jest.clearAllMocks();
    (listTestCases as jest.Mock).mockResolvedValue({ data: [] });
    (getListTestCaseBySearch as jest.Mock).mockResolvedValue({ data: [] });
  });

  it('requests status counts with the column entityLink', async () => {
    renderPanel(column);

    await expectRequestedLink(listTestCases, COLUMN_LINK);
  });

  it('searches test cases in the Data Quality tab with the column entityLink', async () => {
    const { getByTestId } = renderPanel(column);

    fireEvent.click(getByTestId('data-quality-tab'));

    await expectRequestedLink(getListTestCaseBySearch, COLUMN_LINK);
  });

  it('requests status counts with the nested column entityLink', async () => {
    renderPanel(nestedColumn);

    await expectRequestedLink(listTestCases, NESTED_COLUMN_LINK);
  });

  it('searches test cases in the Data Quality tab with the nested column entityLink', async () => {
    const { getByTestId } = renderPanel(nestedColumn);

    fireEvent.click(getByTestId('data-quality-tab'));

    await expectRequestedLink(getListTestCaseBySearch, NESTED_COLUMN_LINK);
  });

  it('keeps the table entityLink when the Data Quality tab shows a table', async () => {
    render(<DataQualityTab entityFQN={TABLE_FQN} />);

    await expectRequestedLink(
      getListTestCaseBySearch,
      `<#E::table::${TABLE_FQN}>`
    );
  });
});
