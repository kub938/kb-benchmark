/*
 *  Copyright 2023 Collate.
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
import { act, fireEvent, screen, waitFor } from '@testing-library/react';
import { applyPatch, deepClone, Operation } from 'fast-json-patch';
import { ReactNode } from 'react';
import { MemoryRouter, useParams } from 'react-router-dom';
import TabsLabel from '../../components/common/TabsLabel/TabsLabel.component';
import { useGenericContext } from '../../components/Customization/GenericProvider/GenericContext';
import { GenericTab } from '../../components/Customization/GenericTab/GenericTab';
import { useTestCaseStore } from '../../components/DataQuality/IncidentManager/useTestCase.store';
import PageLayoutV1 from '../../components/PageLayoutV1/PageLayoutV1';
import { OperationPermission } from '../../context/PermissionProvider/PermissionProvider.interface';
import { DetailPageWidgetKeys } from '../../enums/CustomizeDetailPage.enum';
import { EntityTabs, EntityType } from '../../enums/entity.enum';
import { ResourceEntity } from '../../enums/permissions.enum';
import { Table, TableType } from '../../generated/entity/data/table';
import {
  Access,
  Permission,
} from '../../generated/entity/policies/accessControl/resourcePermission';
import { getListTestCaseIncidentStatus } from '../../rest/incidentManagerAPI';
import { getDataQualityLineage } from '../../rest/lineageAPI';
import { getResourcePermission } from '../../rest/permissionAPI';
import { getQueriesList } from '../../rest/queryAPI';
import { getTableDetailsByFQN, patchTableDetails } from '../../rest/tableAPI';
import { getListTestCaseBySearch } from '../../rest/testAPI';
import { renderWithQueryClient } from '../../test/unit/test-utils';
import { getDerivedPermissionFlags } from '../../utils/PermissionDerivation';
import tableClassBase from '../../utils/TableClassBase';
// Mocked globally in src/setupTests.js — imported here only to assert on it.
import { showErrorToast } from '../../utils/ToastUtils';
import TableDetailsPageV1 from './TableDetailsPageV1';

const mockNavigate = jest.fn();

const COMMON_API_FIELDS =
  'columns,followers,joins,tags,owners,dataModel,tableConstraints,schemaDefinition,domains,dataProducts,votes,extension';

// The page now reads permissions via useEntityPermissions rather than the raw
// PermissionProvider context, so mocking that hook (instead of the old
// getEntityPermissionByFqn REST boundary) is what drives the page's permission-gated
// behavior in these tests. mockUseEntityPermissions is asserted against directly (see
// "should fetch permissions" below) so it needs a `mock`-prefixed name to be usable inside
// the (hoisted) jest.mock factory below.
const mockUseEntityPermissions = jest.fn();

/**
 * Configures the mocked useEntityPermissions hook to return the flags derived from a raw
 * OperationPermission object — mirroring the shape tests used to hand to the mocked
 * getEntityPermissionByFqn, but run through the real {@link getDerivedPermissionFlags} so
 * the derived flags (e.g. the ViewAll fallback for an unset field-level permission) stay
 * accurate without every test having to hand-compute them.
 *
 * Deliberately does NOT merge `overrides` onto a fully-populated default (e.g.
 * DEFAULT_ENTITY_PERMISSION): getPrioritizedViewPermission/getPrioritizedEditPermission
 * fall back to ViewAll/EditAll only when the field-specific key is truly *absent* (lodash
 * `has()`), not merely `false`. The real backend response (see getOperationPermissions in
 * PermissionsUtils.ts) already omits operations a policy doesn't mention, so a partial
 * object here is the faithful mock, not a shortcut — filling in every key with `false`
 * would silently defeat the fallback (caught a real test failure during this conversion).
 *
 * Uses mockReturnValue rather than mockImplementationOnce because React re-renders can call
 * the hook more than once during a test.
 */
const setMockPermissions = (
  overrides: Partial<OperationPermission> = {},
  {
    isLoading = false,
    error = null as unknown,
  }: { isLoading?: boolean; error?: unknown } = {}
) => {
  const permissions = overrides as OperationPermission;
  mockUseEntityPermissions.mockReturnValue({
    permissions,
    isLoading,
    error,
    refresh: jest.fn(),
    ...getDerivedPermissionFlags(permissions, false),
  });
};

// Raw backend answer for GET /permissions/query; decides whether the Queries tab exists.
let mockQueryResourcePermissions: Permission[] = [
  { operation: 'ViewBasic', access: Access.Allow } as Permission,
];

jest.mock('../../rest/permissionAPI', () => ({
  getResourcePermission: jest.fn(() =>
    Promise.resolve({ permissions: mockQueryResourcePermissions })
  ),
}));

jest.mock('../../hooks/useEntityPermissions/useEntityPermissions', () => ({
  useEntityPermissions: (...args: unknown[]) =>
    mockUseEntityPermissions(...args),
}));

jest.mock('../../rest/tableAPI', () => ({
  getTableDetailsByFQN: jest.fn().mockImplementation(() =>
    Promise.resolve({
      name: 'test',
      id: '123',
      columns: [],
    })
  ),
  getTableColumnsByFQN: jest.fn().mockImplementation(() =>
    Promise.resolve({
      data: [],
      paging: { total: 0 },
    })
  ),
  addFollower: jest.fn(),
  patchTableDetails: jest.fn(),
  removeFollower: jest.fn(),
  restoreTable: jest.fn(),
  updateTablesVotes: jest.fn(),
}));

jest.mock('../../rest/testAPI', () => ({
  ...jest.requireActual('../../rest/testAPI'),
  getListTestCaseBySearch: jest
    .fn()
    .mockResolvedValue({ data: [], paging: { total: 0 } }),
}));

jest.mock('../../rest/incidentManagerAPI', () => ({
  ...jest.requireActual('../../rest/incidentManagerAPI'),
  getListTestCaseIncidentStatus: jest
    .fn()
    .mockResolvedValue({ data: [], paging: { total: 0 } }),
}));

jest.mock('../../rest/lineageAPI', () => ({
  ...jest.requireActual('../../rest/lineageAPI'),
  getDataQualityLineage: jest.fn().mockResolvedValue({ nodes: [], edges: [] }),
}));

jest.mock('../../rest/suggestionsAPI', () => ({
  getSuggestionsList: jest.fn().mockImplementation(() => Promise.resolve([])),
}));

jest.mock('../../utils/RecentActivityUtils', () => ({
  ...jest.requireActual('../../utils/RecentActivityUtils'),
  addToRecentViewed: jest.fn(),
}));
jest.mock('../../hooks/useEntityFeedCounts', () => ({
  useEntityFeedCounts: jest.fn().mockReturnValue({
    feedCount: jest.requireActual('../../constants/entity.constants')
      .FEED_COUNT_INITIAL_DATA,
    getEntityFeedCount: jest.fn(),
    handleFeedCount: jest.fn(),
  }),
}));
jest.mock('../../utils/FqnUtils', () => ({
  getPartialNameFromTableFQN: jest.fn().mockImplementation(() => 'fqn'),
  getTableFQNFromColumnFQN: jest.fn(),
}));
jest.mock('../../utils/RouterUtils', () => ({
  getEntityDetailsPath: jest.fn().mockReturnValue('/table/fqn/sample_data'),
  getVersionPath: jest.fn(),
  refreshPage: jest.fn(),
}));
jest.mock('../../utils/TagsUtils', () => ({
  sortTagsCaseInsensitive: jest.fn(),
}));

jest.mock('../../rest/queryAPI', () => ({
  getQueriesList: jest.fn(),
}));

jest.mock(
  '../../components/ActivityFeed/ActivityFeedTab/ActivityFeedTab.component',
  () => ({
    ActivityFeedTab: jest
      .fn()
      .mockImplementation(() => <p>testActivityFeedTab</p>),
  })
);

jest.mock(
  '../../components/ActivityFeed/ActivityThreadPanel/ActivityThreadPanel',
  () => {
    return jest.fn().mockImplementation(() => <p>testActivityThreadPanel</p>);
  }
);

jest.mock('../../components/common/EntityDescription/Description', () => {
  return jest.fn().mockImplementation(() => <p>testDescription</p>);
});
// Distinct sentinel so "skeleton shown" assertions don't collide with other components
// that render data-testid="loader".
jest.mock(
  '../../components/Entity/EntityDetailsPageSkeleton/EntityDetailsPageSkeleton',
  () => {
    return jest.fn().mockImplementation(() => <p>testPermissionSkeleton</p>);
  }
);

jest.mock('../../components/common/QueryViewer/QueryViewer.component', () => {
  return jest.fn().mockImplementation(() => <p>testQueryViewer</p>);
});

jest.mock('../../components/PageLayoutV1/PageLayoutV1', () => {
  return jest.fn().mockImplementation(({ children }) => <p>{children}</p>);
});

jest.mock(
  '../../components/DataAssets/DataAssetsHeader/DataAssetsHeader.component',
  () => ({
    DataAssetsHeader: jest
      .fn()
      .mockImplementation(({ badge, breadcrumbData }) => (
        <div>
          testDataAssetsHeader
          {badge}
          <span data-testid="header-breadcrumb-data">
            {JSON.stringify(breadcrumbData)}
          </span>
        </div>
      )),
  })
);

jest.mock('../../components/Lineage/Lineage/Lineage', () => ({
  Lineage: ({ children }: { children: ReactNode }) => <>{children}</>,
}));

jest.mock('../../components/Lineage/Lineage.component', () => {
  return jest
    .fn()
    .mockImplementation(({ hasEditAccess }: { hasEditAccess: boolean }) => (
      <p data-has-edit-access={String(hasEditAccess)}>testEntityLineage</p>
    ));
});

jest.mock(
  '../../components/Database/SampleDataTable/SampleDataTable.component',
  () => {
    return jest.fn().mockImplementation(() => <p>testSampleDataTable</p>);
  }
);

// Mock removed - TableProfiler component doesn't exist as a single file anymore
// jest.mock(
//   '../../components/Database/Profiler/TableProfiler/TableProfiler',
//   () => {
//     return jest.fn().mockImplementation(() => <p>testTableProfiler</p>);
//   }
// );

jest.mock('../../components/Database/TableQueries/TableQueries', () => {
  return jest.fn().mockImplementation(() => <p>testTableQueries</p>);
});

jest.mock('../../components/common/TabsLabel/TabsLabel.component', () => {
  return jest.fn().mockImplementation(({ name }) => <p>{name}</p>);
});

jest.mock('../../components/Tag/TagsContainerV2/TagsContainerV2', () => {
  return jest.fn().mockImplementation(() => <p>testTagsContainerV2</p>);
});

jest.mock('./FrequentlyJoinedTables/FrequentlyJoinedTables.component', () => ({
  FrequentlyJoinedTables: jest
    .fn()
    .mockImplementation(() => <p>testFrequentlyJoinedTables</p>),
}));

jest.mock('./FrequentlyJoinedTables/FrequentlyJoinedTables.component', () => ({
  FrequentlyJoinedTables: jest
    .fn()
    .mockImplementation(() => <p>testFrequentlyJoinedTables</p>),
}));

jest.mock(
  '../../components/ActivityFeed/ActivityFeedProvider/ActivityFeedProvider',
  () => ({
    useActivityFeedProvider: jest.fn().mockImplementation(() => ({
      postFeed: jest.fn(),
      deleteFeed: jest.fn(),
      updateFeed: jest.fn(),
    })),
    __esModule: true,
    default: 'ActivityFeedProvider',
  })
);

jest.mock(
  '../../components/Suggestions/SuggestionsProvider/SuggestionsProvider',
  () => ({
    useSuggestionsContext: jest.fn().mockImplementation(() => ({
      suggestions: [],
      suggestionsByUser: new Map(),
      selectedUserSuggestions: [],
      entityFqn: 'fqn',
      loading: false,
      allSuggestionsUsers: [],
      onUpdateActiveUser: jest.fn(),
      fetchSuggestions: jest.fn(),
      acceptRejectSuggestion: jest.fn(),
    })),
    __esModule: true,
    default: 'SuggestionsProvider',
  })
);

jest.mock('react-router-dom', () => ({
  ...jest.requireActual('react-router-dom'),
  useParams: jest
    .fn()
    .mockImplementation(() => ({ fqn: 'fqn', tab: 'schema' })),
  useNavigate: jest.fn().mockImplementation(() => mockNavigate),
}));

jest.mock('../../components/common/Loader/Loader', () => ({
  __esModule: true,
  default: jest.fn().mockImplementation(() => <>testLoader</>),
  PageLoader: jest
    .fn()
    .mockImplementation(() => <div data-testid="loader">Loader</div>),
}));


jest.mock('../../hoc/LimitWrapper', () => {
  return jest
    .fn()
    .mockImplementation(({ children }) => <>LimitWrapper{children}</>);
});

// Stands for the tag panel: hands out what the page gives its widgets.
let mockPage:
  | { data: Table; onUpdate: (table: Table) => Promise<void> }
  | undefined;
jest.mock('../../components/Customization/GenericTab/GenericTab', () => {
  const { useGenericContext: useContext } = jest.requireActual(
    '../../components/Customization/GenericProvider/GenericContext'
  );

  return {
    GenericTab: () => {
      mockPage = useContext();

      return <>GenericTab</>;
    },
  };
});

jest.unmock('../../utils/ToastUtils');
const mockToast = jest.fn();
jest.mock('@openmetadata/ui-core-components', () => {
  const actual = jest.requireActual('@openmetadata/ui-core-components');

  return {
    ...actual,
    toast: {
      ...actual.toast,
      error: (...args: unknown[]) => mockToast(...args),
      warning: (...args: unknown[]) => mockToast(...args),
    },
  };
});

jest.mock(
  '../../context/RuleEnforcementProvider/RuleEnforcementProvider',
  () => ({
    useRuleEnforcementProvider: jest.fn().mockImplementation(() => ({
      fetchRulesForEntity: jest.fn(),
      getRulesForEntity: jest.fn(),
      getEntityRuleValidation: jest.fn(),
    })),
  })
);


type Label = NonNullable<Table['tags']>[number];

const tag = (tagFQN: string) =>
  ({
    tagFQN,
    source: 'Classification',
    labelType: 'Manual',
    state: 'Confirmed',
  } as Label);
const term = (tagFQN: string) =>
  ({ ...tag(tagFQN), source: 'Glossary', style: { color: '#123456' } } as Label);

describe('saving tags from a page that has been open for a while', () => {
  let stored: Table;

  const names = () => (stored.tags ?? []).map(({ tagFQN }) => tagFQN).sort();

  const openPage = async (...tags: Label[]) => {
    stored = {
      id: '123',
      name: 'orders',
      fullyQualifiedName: 'svc.db.sch.orders',
      description: 'old',
      columns: [],
      tags,
    } as unknown as Table;
    await act(async () => {
      renderWithQueryClient(
        <MemoryRouter>
          <TableDetailsPageV1 />
        </MemoryRouter>
      );
    });

    await waitFor(() => expect(mockPage?.data?.tags).toHaveLength(tags.length));
  };

  const save = async (change: Partial<Table>) => {
    await act(async () => {
      await mockPage!.onUpdate({ ...mockPage!.data, ...change });
    });
  };

  const messages = () => mockToast.mock.calls.map(([message]) => message);

  beforeEach(() => {
    mockToast.mockClear();
    mockPage = undefined;
    setMockPermissions({ ViewAll: true, EditAll: true });
    (getTableDetailsByFQN as jest.Mock).mockImplementation(async () =>
      deepClone(stored)
    );
    // PATCH of the server: all operations or none, against what is stored now.
    (patchTableDetails as jest.Mock).mockImplementation(
      async (_id: string, patch: Operation[]) => {
        try {
          stored = applyPatch(deepClone(stored), patch, true).newDocument;
        } catch (error) {
          const { operation } = error as { operation?: Operation };
          const message =
            operation?.op === 'test'
              ? `The JSON Patch operation 'test' failed for path '${operation.path}'`
              : `JSON Patch operation 0 ('${operation?.op}' at '${operation?.path}') does not apply to the current version of the entity: Non-existing name/value pair in the object for key style`;
          throw Object.assign(new Error('Request failed'), {
            config: { method: 'patch' },
            response: { status: 400, data: { code: 400, message } },
          });
        }

        return deepClone(stored);
      }
    );
  });

  // Either the save keeps the other tag, or it stops and says so.
  const expectNothingLost = (other: string, mine: string[]) => {
    expect(names()).toContain(other);

    if (messages().length === 0) {
      expect(names()).toEqual([other, ...mine].sort());
    }
    messages().forEach((message) => {
      expect(message).not.toMatch(/JSON Patch|name\/value|key style/);
    });
  };

  it('does not silently drop a tag that someone added meanwhile', async () => {
    await openPage(...['A.Internal', 'A.PII', 'B.Country', 'B.Email'].map(tag));
    stored = {
      ...stored,
      tags: ['A.Internal', 'A.PII', 'A.Public', 'B.Country', 'B.Email'].map(tag),
    };
    await save({
      tags: ['A.PII', 'B.Country', 'B.Email', 'B.Name'].map(tag),
    });

    expectNothingLost('A.Public', ['A.PII', 'B.Country', 'B.Email', 'B.Name']);
  });

  it('does not silently drop a tag that was added in front', async () => {
    await openPage(tag('C.One'), tag('C.Two'));
    stored = { ...stored, tags: [tag('A.New'), tag('C.One'), tag('C.Two')] };
    await save({ tags: [tag('C.Two')] });

    expectNothingLost('A.New', ['C.Two']);
  });

  it('does not show the raw error when styled terms moved', async () => {
    await openPage(tag('A.Internal'), term('G.Customer'), tag('Z.Last'));
    stored = {
      ...stored,
      tags: [tag('A.Internal'), tag('A.Public'), term('G.Customer'), tag('Z.Last')],
    };
    await save({ tags: [term('G.Customer'), tag('Z.Last')] });

    expectNothingLost('A.Public', ['G.Customer', 'Z.Last']);
  });

  it('saves as before when nobody changed the tags', async () => {
    await openPage(...['A.Internal', 'A.PII', 'B.Country'].map(tag));
    await save({ tags: ['A.PII', 'B.Country', 'B.Name'].map(tag) });

    expect(names()).toEqual(['A.PII', 'B.Country', 'B.Name']);
    expect(messages()).toEqual([]);
  });

  it('still saves a description after someone else changed the tags', async () => {
    await openPage(tag('A.PII'));
    stored = { ...stored, tags: [tag('A.PII'), tag('A.Public')] };
    await save({ description: 'new' });

    expect(stored.description).toBe('new');
    expect(names()).toEqual(['A.PII', 'A.Public']);
    expect(messages()).toEqual([]);
  });
});
