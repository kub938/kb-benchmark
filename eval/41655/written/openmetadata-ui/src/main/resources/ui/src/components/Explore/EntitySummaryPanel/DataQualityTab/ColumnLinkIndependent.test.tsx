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
import { act, render, waitFor } from '@testing-library/react';
import {
  EntityReference,
  TestCase,
  TestCaseStatus,
} from '../../../../generated/tests/testCase';
import {
  Severities,
  TestCaseResolutionStatus,
  TestCaseResolutionStatusTypes,
} from '../../../../generated/tests/testCaseResolutionStatus';
import { DataQualityTest } from '../../../common/DataQualitySection/DataQualitySection.interface';
import DataQualityTab from './DataQualityTab';
import { TranslationOptions } from './DataQualityTab.interface';

// Mock react-router-dom
jest.mock('react-router-dom', () => ({
  ...jest.requireActual('react-router-dom'),
  Link: jest.fn().mockImplementation(({ children, to, ...props }) => (
    <a data-testid="router-link" href={to} {...props}>
      {children}
    </a>
  )),
}));

// Mock react-i18next
jest.mock('react-i18next', () => ({
  useTranslation: jest.fn().mockReturnValue({
    t: (key: string, options?: TranslationOptions) => {
      if (options) {
        return `${key} - ${JSON.stringify(options)}`;
      }

      return key;
    },
  }),
}));

jest.mock(
  '../../../DataQuality/IncidentManager/Severity/Severity.component',
  () => ({
    __esModule: true,
    default: jest
      .fn()
      .mockImplementation(({ severity }) => (
        <div data-testid="severity-badge">SEVERITY - {severity}</div>
      )),
  })
);

// Mock child components
jest.mock('../../../common/DataQualitySection/DataQualitySection', () => {
  return jest
    .fn()
    .mockImplementation(({ tests, totalTests, onEdit, onFilterChange }) => (
      <div data-testid="data-quality-section">
        <div data-testid="total-tests">{totalTests}</div>
        {tests.map((test: DataQualityTest) => (
          <div
            data-testid={`test-${test.type}`}
            key={test.type}
            role="button"
            tabIndex={0}
            onClick={() => onFilterChange?.(test.type)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                onFilterChange?.(test.type);
              }
            }}>
            {test.count}
          </div>
        ))}
        <button data-testid="edit-button" onClick={onEdit}>
          Edit
        </button>
      </div>
    ));
});

jest.mock('../../../common/Loader/Loader', () => {
  return jest.fn().mockImplementation(({ size }) => (
    <div data-size={size} data-testid="loader">
      Loading...
    </div>
  ));
});

jest.mock('../../../common/StatusBadge/StatusBadgeV2.component', () => {
  return jest.fn().mockImplementation(({ className, label, status }) => (
    <div
      className={className}
      data-label={label}
      data-status={status}
      data-testid="status-badge">
      {label}
    </div>
  ));
});

// Mock SearchBarComponent
jest.mock('../../../common/SearchBarComponent/SearchBar.component', () => ({
  __esModule: true,
  default: jest
    .fn()
    .mockImplementation(({ onSearch, placeholder, searchValue }) => (
      <div data-testid="search-bar">
        <input
          aria-label={placeholder}
          data-testid="search-input"
          placeholder={placeholder}
          value={searchValue}
          onChange={(e) => onSearch(e.target.value)}
        />
      </div>
    )),
}));

// Mock API functions
jest.mock('../../../../rest/testAPI', () => ({
  getListTestCaseBySearch: jest.fn(),
}));

jest.mock('../../../../rest/incidentManagerAPI', () => ({
  getListTestCaseIncidentStatus: jest.fn(),
}));

jest.mock('../../../../utils/i18next/LocalUtil', () => ({
  default: { t: jest.fn().mockReturnValue('') },
  t: jest.fn().mockReturnValue(''),
  translateWithNestedKeys: jest.fn().mockReturnValue(''),
  Transi18next: jest
    .fn()
    .mockImplementation(({ i18nKey }) => (
      <span data-testid="trans-i18next">{i18nKey}</span>
    )),
}));



jest.mock('../../../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
}));

jest.mock('../../../../utils/date-time/DateTimeUtils', () => ({
  getCurrentMillis: jest.fn().mockReturnValue(1234567890),
  getEpochMillisForPastDays: jest.fn().mockReturnValue(1234567890),
  getStartOfDayInMillis: jest.fn().mockImplementation((val) => val),
  getEndOfDayInMillis: jest.fn().mockImplementation((val) => val),
}));

jest.mock('../../../../utils/EntityPureUtils', () => ({
  ENTITY_LINK_SEPARATOR: '::',
  getColumnNameFromEntityLink: jest
    .fn()
    .mockImplementation((entityLink: string) => {
      if (entityLink.includes('::columns::')) {
        const parts = entityLink.split('::columns::');

        return parts.at(-1);
      }

      return null;
    }),
}));

jest.mock('../../../../utils/RouterUtils', () => ({
  getTestCaseDetailPagePath: jest.fn().mockReturnValue('/test-case-path'),
}));

jest.mock('@openmetadata/ui-core-components', () => ({
  ...jest.requireActual('@openmetadata/ui-core-components'),
  Owner: jest
    .fn()
    .mockImplementation(
      ({
        owners,
        placeHolder,
      }: {
        owners?: Array<{ id?: string; displayName?: string; name?: string }>;
        placeHolder?: string;
      }) => {
        if (owners && owners.length > 0) {
          return (
            <>
              {owners.map((owner, i) => (
                <span key={owner.id ?? i}>
                  <div data-testid="avatar">Avatar</div>
                  <span>{owner.displayName || owner.name}</span>
                </span>
              ))}
            </>
          );
        }

        return placeHolder ? <span>{placeHolder}</span> : null;
      }
    ),
}));

const mockEntityFQN = 'test.entity.fqn';

const mockTestCases: TestCase[] = [
  {
    id: 'test-case-1',
    name: 'Test Case 1',
    fullyQualifiedName: 'test.entity.fqn::columns::column1',
    entityLink: 'test.entity.fqn::columns::column1',
    testCaseResult: {
      testCaseStatus: TestCaseStatus.Success,
      timestamp: 1234567890,
    },
    testDefinition: { id: 'test-definition-1' } as EntityReference,
    testSuite: { id: 'test-suite-1' } as EntityReference,
  },
  {
    id: 'test-case-2',
    name: 'Test Case 2',
    fullyQualifiedName: 'test.entity.fqn::columns::column2',
    entityLink: 'test.entity.fqn::columns::column2',
    testCaseResult: {
      testCaseStatus: TestCaseStatus.Failed,
      timestamp: 1234567890,
    },
    incidentId: 'incident-1',
    testDefinition: { id: 'test-definition-1' } as EntityReference,
    testSuite: { id: 'test-suite-1' } as EntityReference,
  },
  {
    id: 'test-case-3',
    name: 'Test Case 3',
    fullyQualifiedName: 'test.entity.fqn::columns::column3',
    entityLink: 'test.entity.fqn::columns::column3',
    testCaseResult: {
      testCaseStatus: TestCaseStatus.Aborted,
      timestamp: 1234567890,
    },
    testDefinition: { id: 'test-definition-1' } as EntityReference,
    testSuite: { id: 'test-suite-1' } as EntityReference,
  },
];

const mockIncidents: TestCaseResolutionStatus[] = [
  {
    id: 'incident-1',
    testCaseResolutionStatusType: TestCaseResolutionStatusTypes.New,
    testCaseReference: {
      id: 'test-case-1',
      type: 'testCase',
      displayName: 'Test Case 1',
      name: 'test_case_1',
      fullyQualifiedName: 'test.entity.fqn::columns::column1',
    },
    severity: Severities.Severity1,
    timestamp: 1234567890,
  },
  {
    id: 'incident-2',
    testCaseResolutionStatusType: TestCaseResolutionStatusTypes.Assigned,
    testCaseReference: {
      id: 'test-case-2',
      type: 'testCase',
      displayName: 'Test Case 2',
      name: 'test_case_2',
      fullyQualifiedName: 'test.entity.fqn::columns::column2',
    },
    testCaseResolutionStatusDetails: {
      assignee: {
        id: 'john.doe',
        type: 'user',
        displayName: 'John Doe',
        name: 'john.doe',
      },
    },
    severity: Severities.Severity2,
    timestamp: 1234567890,
  },
];

const defaultProps = {
  entityFQN: mockEntityFQN,
};


describe('DataQualityTab test case request', () => {
  const { getListTestCaseBySearch } = jest.requireMock(
    '../../../../rest/testAPI'
  );
  const { getListTestCaseIncidentStatus } = jest.requireMock(
    '../../../../rest/incidentManagerAPI'
  );
  const TABLE = 'my_service.my_db.my_schema.my_table';

  const linksFor = async (fqn: string, isColumn: boolean) => {
    getListTestCaseBySearch.mockResolvedValue({ data: [] });
    getListTestCaseIncidentStatus.mockResolvedValue({ data: [] });
    await act(async () => {
      render(<DataQualityTab entityFQN={fqn} isColumnDetailPanel={isColumn} />);
    });
    await waitFor(() => expect(getListTestCaseBySearch).toHaveBeenCalled());

    return new Set(
      getListTestCaseBySearch.mock.calls.map(
        ([params]: [{ entityLink: string }]) => params.entityLink
      )
    );
  };

  it('names the table and the column when a column is shown', async () => {
    expect(await linksFor(`${TABLE}.my_column`, true)).toEqual(
      new Set([`<#E::table::${TABLE}::columns::my_column>`])
    );
  });

  it('names a nested column by its whole path', async () => {
    expect(await linksFor(`${TABLE}.address.zip`, true)).toEqual(
      new Set([`<#E::table::${TABLE}::columns::address.zip>`])
    );
  });

  it('still asks for the table itself when a table is shown', async () => {
    expect(await linksFor(TABLE, false)).toEqual(
      new Set([`<#E::table::${TABLE}>`])
    );
  });
});
