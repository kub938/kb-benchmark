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
import { act, fireEvent, waitFor } from '@testing-library/react';
import { AxiosError } from 'axios';
import { lowerCase } from 'lodash';
import { EntityType } from '../../../enums/entity.enum';
import { Column, State, Table } from '../../../generated/entity/data/table';
import { LabelType } from '../../../generated/tests/testCase';
import { DataType } from '../../../generated/tests/testDefinition';
import { TagSource } from '../../../generated/type/tagLabel';
import { getTypeByFQN } from '../../../rest/metadataTypeAPI';
import { getColumnByFQN } from '../../../rest/tableAPI';
import { listTestCases } from '../../../rest/testAPI';
import { renderWithQueryClient } from '../../../test/unit/test-utils';
import { useGenericContext } from '../../Customization/GenericProvider/GenericContext';
import { ColumnDetailPanel } from './ColumnDetailPanel.component';

jest.mock('react-i18next', () => ({
  useTranslation: jest.fn().mockReturnValue({
    t: (key: string, options?: Record<string, unknown>) => {
      if (options) {
        return `${key} - ${JSON.stringify(options)}`;
      }

      return key;
    },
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
  Button: jest.fn().mockImplementation(
    ({
      children,
      onClick,
      'data-testid': testId,
      isDisabled,
    }: React.PropsWithChildren<{
      onClick?: React.MouseEventHandler;
      'data-testid'?: string;
      isDisabled?: boolean;
      [key: string]: unknown;
    }>) => (
      <button data-testid={testId} disabled={isDisabled} onClick={onClick}>
        {children}
      </button>
    )
  ),
  Tooltip: ({ children }: React.PropsWithChildren) => children,
}));

jest.mock('../../../assets/svg/down-arrow-icon.svg', () => ({
  ReactComponent: () => <div data-testid="arrow-down-icon">ArrowDown</div>,
}));

jest.mock('../../../assets/svg/up-arrow-icon.svg', () => ({
  ReactComponent: () => <div data-testid="arrow-up-icon">ArrowUp</div>,
}));

jest.mock('../../common/DescriptionSection/DescriptionSection', () => ({
  __esModule: true,
  default: jest
    .fn()
    .mockImplementation(
      ({ onDescriptionUpdate, description, hasPermission }) => (
        <div
          data-has-permission={String(hasPermission)}
          data-testid="description-section">
          <span>Description: {description || 'No description'}</span>
          {onDescriptionUpdate && (
            <button
              data-testid="update-description"
              onClick={async () => {
                await onDescriptionUpdate('Updated description');
              }}>
              Update Description
            </button>
          )}
        </div>
      )
    ),
}));

jest.mock('../../common/TagsSection/TagsSection', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(({ onTagsUpdate, tags }) => (
    <div data-testid="tags-section">
      <span>Tags: {tags?.length || 0}</span>
      {onTagsUpdate && (
        <button
          data-testid="update-tags"
          onClick={async () => {
            try {
              await onTagsUpdate([
                {
                  tagFQN: 'tag1',
                  source: TagSource.Classification,
                },
              ]);
            } catch {
              // Error is handled by the component
            }
          }}>
          Update Tags
        </button>
      )}
    </div>
  )),
}));

jest.mock('../../common/GlossaryTermsSection/GlossaryTermsSection', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(({ onGlossaryTermsUpdate, tags }) => (
    <div data-testid="glossary-terms-section">
      <span>Glossary Terms: {tags?.length || 0}</span>
      {onGlossaryTermsUpdate && (
        <button
          data-testid="update-glossary-terms"
          onClick={async () => {
            try {
              await onGlossaryTermsUpdate([
                {
                  tagFQN: 'glossary1',
                  source: TagSource.Glossary,
                },
              ]);
            } catch {
              // Error is handled by the component
            }
          }}>
          Update Glossary Terms
        </button>
      )}
    </div>
  )),
}));

jest.mock('../../common/DataQualitySection/DataQualitySection', () => ({
  __esModule: true,
  default: jest
    .fn()
    .mockImplementation(() => (
      <div data-testid="data-quality-section">Data Quality</div>
    )),
}));

jest.mock('../../common/Loader/Loader', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(({ size }) => (
    <div data-size={size} data-testid="loader">
      Loading...
    </div>
  )),
}));

jest.mock('../../Entity/EntityRightPanel/EntityRightPanelVerticalNav', () => ({
  __esModule: true,
  default: jest
    .fn()
    .mockImplementation(() => (
      <div data-testid="vertical-nav">Vertical Nav</div>
    )),
}));

jest.mock(
  '../../Explore/EntitySummaryPanel/CustomPropertiesSection/CustomPropertiesSection',
  () => ({
    __esModule: true,
    default: jest
      .fn()
      .mockImplementation(() => (
        <div data-testid="custom-properties-section">Custom Properties</div>
      )),
  })
);

jest.mock(
  '../../Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab',
  () => ({
    __esModule: true,
    default: jest
      .fn()
      .mockImplementation(() => (
        <div data-testid="data-quality-tab">Data Quality Tab</div>
      )),
  })
);

jest.mock(
  '../../Explore/EntitySummaryPanel/LineageTab/LineageTabContent',
  () => ({
    __esModule: true,
    default: jest
      .fn()
      .mockImplementation(() => (
        <div data-testid="lineage-tab">Lineage Tab</div>
      )),
  })
);

jest.mock('./KeyProfileMetrics/KeyProfileMetrics.component', () => ({
  KeyProfileMetrics: jest
    .fn()
    .mockImplementation(() => (
      <div data-testid="key-profile-metrics">Key Profile Metrics</div>
    )),
}));

jest.mock('../../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
  showSuccessToast: jest.fn(),
}));

jest.mock('../../../rest/tableAPI', () => ({
  updateTableColumn: jest.fn(),
  getColumnByFQN: jest.fn().mockResolvedValue({
    name: 'test_column',
    dataType: 'VARCHAR',
    fullyQualifiedName: 'test_db.test_schema.test_table.test_column',
    tags: [],
  }),
}));

jest.mock('../../../rest/testAPI', () => ({
  listTestCases: jest.fn().mockResolvedValue({
    data: [],
  }),
}));

jest.mock('../../../rest/metadataTypeAPI', () => ({
  getTypeByFQN: jest.fn().mockResolvedValue({
    id: 'test-type-id',
    name: 'column',
    fullyQualifiedName: 'column',
  }),
}));

jest.mock('../../Customization/GenericProvider/GenericContext', () => ({
  useGenericContext: jest.fn().mockReturnValue({
    permissions: {
      EditTags: true,
      EditGlossaryTerms: true,
      EditDescription: true,
      EditAll: false,
      ViewAll: true,
      ViewCustomFields: true,
    },
  }),
}));

jest.mock('../../../utils/DataQuality/DataQualityUtils', () => ({
  calculateTestCaseStatusCounts: jest
    .fn()
    .mockImplementation(
      (testCases: Array<{ testCaseResult?: { testCaseStatus?: string } }>) => {
        return (testCases || []).reduce(
          (
            acc: {
              success: number;
              failed: number;
              aborted: number;
              total: number;
            },
            testCase: { testCaseResult?: { testCaseStatus?: string } }
          ) => {
            const status = lowerCase(testCase.testCaseResult?.testCaseStatus);
            if (status) {
              switch (status) {
                case 'success':
                  acc.success++;

                  break;
                case 'failed':
                  acc.failed++;

                  break;
                case 'aborted':
                  acc.aborted++;

                  break;
              }
              acc.total++;
            }

            return acc;
          },
          { success: 0, failed: 0, aborted: 0, total: 0 }
        );
      }
    ),
}));

jest.mock('../../../utils/EntityNameUtils', () => ({
  getColumnDisplayName: jest.requireActual('../../../utils/EntityNameUtils')
    .getColumnDisplayName,
  getReadableColumnName: jest.requireActual('../../../utils/EntityNameUtils')
    .getReadableColumnName,
  getEntityName: jest
    .fn()
    .mockImplementation((entity) => entity?.displayName || entity?.name || ''),
}));

jest.mock('../../../utils/EntitySummaryPanelUtils', () => ({
  toEntityData: jest.fn().mockImplementation((column) => {
    if (!column) {
      return undefined;
    }

    const extension =
      'extension' in column &&
      typeof column.extension === 'object' &&
      column.extension !== null
        ? (column.extension as Table['extension'])
        : undefined;

    const entityData: {
      extension?: Table['extension'];
      [key: string]: unknown;
    } = {};
    if (extension) {
      entityData.extension = extension;
    }

    return entityData;
  }),
}));

jest.mock('../../../utils/StringUtils', () => ({
  getErrorText: jest
    .fn()
    .mockImplementation(
      (error: Error, defaultMessage: string) =>
        error?.message || defaultMessage || 'Error'
    ),
  getEncodedFqn: jest.fn().mockImplementation((fqn: string) => fqn),
  getDecodedFqn: jest.fn().mockImplementation((fqn: string) => fqn),
}));

jest.mock('../../../utils/RichTextStringUtils', () => ({
  stringToHTML: jest.fn().mockImplementation((str) => str),
}));

jest.mock('../../../utils/TablePureUtils', () => ({
  flattenColumns: jest.fn().mockImplementation((columns) => columns || []),
  // The real one: this file is about the link that reaches the server.
  generateEntityLink: jest.requireActual('../../../utils/TablePureUtils')
    .generateEntityLink,
  getDataTypeDisplay: jest.fn().mockReturnValue('VARCHAR'),
  mergeTagsWithGlossary: jest
    .fn()
    .mockImplementation(
      (
        columnTags: Array<{ source: TagSource }> | undefined,
        updatedTags: Array<{ source: TagSource }> | undefined
      ) => {
        const existingGlossaryTags =
          columnTags?.filter((tag) => tag.source === TagSource.Glossary) || [];
        const updatedTagsWithoutGlossary =
          updatedTags?.filter((tag) => tag.source !== TagSource.Glossary) || [];

        return [...updatedTagsWithoutGlossary, ...existingGlossaryTags];
      }
    ),
  mergeGlossaryWithTags: jest
    .fn()
    .mockImplementation(
      (
        columnTags: Array<{ source: TagSource }> | undefined,
        updatedGlossaryTerms: Array<{ source: TagSource }> | undefined
      ) => {
        const nonGlossaryTags =
          columnTags?.filter((tag) => tag.source !== TagSource.Glossary) || [];

        return [...nonGlossaryTags, ...(updatedGlossaryTerms || [])];
      }
    ),
  findOriginalColumnIndex: jest
    .fn()
    .mockImplementation((column: Column, allColumns: Column[]) => {
      return allColumns.findIndex(
        (col: Column) => col.fullyQualifiedName === column.fullyQualifiedName
      );
    }),
  buildColumnBreadcrumbPath: jest
    .fn()
    .mockImplementation((column: Column | null) => {
      if (!column?.fullyQualifiedName) {
        return [];
      }

      return [column];
    }),
  normalizeTags: jest
    .fn()
    .mockImplementation((tags: Array<{ source: TagSource }> | undefined) => {
      if (!tags || tags.length === 0) {
        return [];
      }

      // Remove style property from glossary terms
      return tags.map((tag) => {
        if (tag.source === TagSource.Glossary) {
          const { style: _style, ...tagWithoutStyle } = tag as {
            source: TagSource;
            style?: unknown;
          };

          return tagWithoutStyle;
        }

        return tag;
      });
    }),
}));


describe('ColumnDetailPanel test case request', () => {
  const column = (name: string): Column =>
    ({
      name: name.split('.').pop(),
      fullyQualifiedName: `my_service.my_db.my_schema.my_table.${name}`,
      dataType: DataType.String,
      tags: [],
    } as Column);

  const open = async (shown: Column) => {
    (getColumnByFQN as jest.Mock).mockResolvedValue(shown);
    (listTestCases as jest.Mock).mockResolvedValue({ data: [] });
    await act(async () => {
      renderWithQueryClient(
        <ColumnDetailPanel
          isOpen
          allColumns={[shown]}
          column={shown}
          entityType={EntityType.TABLE}
          tableConstraints={[]}
          tableFqn="my_service.my_db.my_schema.my_table"
          onClose={jest.fn()}
        />
      );
    });
    await waitFor(() => expect(listTestCases).toHaveBeenCalled());

    return (listTestCases as jest.Mock).mock.calls.map(
      ([params]) => params.entityLink
    );
  };

  it('names the table and the column', async () => {
    const links = await open(column('my_column'));

    expect(new Set(links)).toEqual(
      new Set([
        '<#E::table::my_service.my_db.my_schema.my_table::columns::my_column>',
      ])
    );
  });

  it('names a nested column by its whole path', async () => {
    const links = await open(column('address.zip'));

    expect(new Set(links)).toEqual(
      new Set([
        '<#E::table::my_service.my_db.my_schema.my_table::columns::address.zip>',
      ])
    );
  });
});
