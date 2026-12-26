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
import { act, waitFor } from '@testing-library/react';
import { applyPatch, Operation } from 'fast-json-patch';
import { cloneDeep } from 'lodash';
import { MemoryRouter } from 'react-router-dom';
import { useGenericContext } from '../../components/Customization/GenericProvider/GenericContext';
import { GenericTab } from '../../components/Customization/GenericTab/GenericTab';
import { DataAssetsHeader } from '../../components/DataAssets/DataAssetsHeader/DataAssetsHeader.component';
import { DataAssetsHeaderProps } from '../../components/DataAssets/DataAssetsHeader/DataAssetsHeader.interface';
import { OperationPermission } from '../../context/PermissionProvider/PermissionProvider.interface';
import { Tag } from '../../generated/entity/classification/tag';
import { Table } from '../../generated/entity/data/table';
import {
  LabelType,
  State,
  TagLabel,
  TagSource,
} from '../../generated/type/tagLabel';
import APIClient from '../../rest/axiosClient';
import { renderWithQueryClient } from '../../test/unit/test-utils';
import {
  showErrorToast,
  showInfoToast,
  showWarningToast,
} from '../../utils/ToastUtils';
import TableDetailsPageV1 from './TableDetailsPageV1';

jest.mock('../../rest/axiosClient', () => ({
  __esModule: true,
  default: {
    get: jest.fn(),
    patch: jest.fn(),
    put: jest.fn(),
    post: jest.fn(),
    delete: jest.fn(),
    interceptors: {
      request: { use: jest.fn(), eject: jest.fn() },
      response: { use: jest.fn(), eject: jest.fn() },
    },
  },
}));

jest.mock('../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
  showSuccessToast: jest.fn(),
  showWarningToast: jest.fn(),
  showInfoToast: jest.fn(),
}));

jest.mock('../../rest/permissionAPI', () => ({
  getResourcePermission: jest.fn(() => Promise.resolve({ permissions: [] })),
}));

jest.mock('../../hooks/useEntityPermissions/useEntityPermissions', () => {
  const permissions = { ViewBasic: true } as OperationPermission;
  const result = {
    permissions,
    isLoading: false,
    error: null,
    refresh: jest.fn(),
    ...jest
      .requireActual('../../utils/PermissionDerivation')
      .getDerivedPermissionFlags(permissions, false),
  };

  return { useEntityPermissions: () => result };
});

jest.mock('../../rest/testAPI', () => ({
  ...jest.requireActual('../../rest/testAPI'),
  getListTestCaseBySearch: jest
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

jest.mock(
  '../../components/ActivityFeed/ActivityFeedTab/ActivityFeedTab.component',
  () => ({ ActivityFeedTab: jest.fn().mockReturnValue(null) })
);

jest.mock(
  '../../components/ActivityFeed/ActivityThreadPanel/ActivityThreadPanel',
  () => jest.fn().mockReturnValue(null)
);

jest.mock(
  '../../components/ActivityFeed/ActivityFeedProvider/ActivityFeedProvider',
  () => ({
    useActivityFeedProvider: jest.fn().mockReturnValue({}),
    __esModule: true,
    default: 'ActivityFeedProvider',
  })
);

jest.mock(
  '../../components/Suggestions/SuggestionsProvider/SuggestionsProvider',
  () => ({
    useSuggestionsContext: jest.fn().mockReturnValue({
      suggestions: [],
      suggestionsByUser: new Map(),
      selectedUserSuggestions: [],
    }),
    __esModule: true,
    default: 'SuggestionsProvider',
  })
);

jest.mock('../../components/PageLayoutV1/PageLayoutV1', () =>
  jest.fn().mockImplementation(({ children }) => <div>{children}</div>)
);

jest.mock(
  '../../components/DataAssets/DataAssetsHeader/DataAssetsHeader.component',
  () => ({ DataAssetsHeader: jest.fn() })
);

jest.mock('../../components/Customization/GenericTab/GenericTab', () => ({
  GenericTab: jest.fn(),
}));

jest.mock('../../hoc/LimitWrapper', () =>
  jest.fn().mockImplementation(({ children }) => <>{children}</>)
);

jest.mock(
  '../../context/RuleEnforcementProvider/RuleEnforcementProvider',
  () => ({
    useRuleEnforcementProvider: jest.fn().mockReturnValue({
      fetchRulesForEntity: jest.fn(),
      getRulesForEntity: jest.fn(),
      getEntityRuleValidation: jest.fn(),
    }),
  })
);

jest.mock('react-router-dom', () => ({
  ...jest.requireActual('react-router-dom'),
  useParams: jest
    .fn()
    .mockImplementation(() => ({ fqn: 'fqn', tab: 'schema' })),
  useNavigate: jest.fn().mockImplementation(() => jest.fn()),
}));

const tag = (tagFQN: string, source = TagSource.Classification): TagLabel => ({
  tagFQN,
  source,
  labelType: LabelType.Manual,
  state: State.Confirmed,
  name: tagFQN.split('.')[1],
});

const INTERNAL = tag('A.Internal');
const PII = tag('A.PII');
const PUBLIC = tag('A.Public');
const COUNTRY = tag('B.Country', TagSource.Glossary);
const EMAIL = tag('B.Email', TagSource.Glossary);
const NAME = tag('B.Name', TagSource.Glossary);

const INITIAL_TAGS = [INTERNAL, PII, COUNTRY, EMAIL];

let serverTable: Table;
let context: ReturnType<typeof useGenericContext<Table>>;
let headerProps: DataAssetsHeaderProps;

const tableReadCount = () =>
  (APIClient.get as jest.Mock).mock.calls.filter(([url]) =>
    String(url).startsWith('/tables/')
  ).length;

const patchMock = () => APIClient.patch as jest.Mock;

const fqns = (tags: TagLabel[] = []) => tags.map((t) => t.tagFQN).sort();

const toastMessages = () =>
  [showErrorToast, showWarningToast, showInfoToast].flatMap((toast) =>
    (toast as jest.Mock).mock.calls.map(([message]) => message)
  );

const expectStaleMessage = () =>
  expect(toastMessages()).toContainEqual(expect.stringMatching(/^message\./));

const renderPage = async () => {
  renderWithQueryClient(
    <MemoryRouter>
      <TableDetailsPageV1 />
    </MemoryRouter>
  );

  await waitFor(() => expect(context?.data?.tags).toHaveLength(4));
};

const saveTags = async (tags: TagLabel[]) => {
  await act(async () => {
    await context.onUpdate({ ...context.data, tags });
  });
};

describe('TableDetailsPageV1 saving tags from a stale screen', () => {
  beforeEach(() => {
    context = undefined as unknown as typeof context;
    serverTable = {
      id: '123',
      name: 'test',
      fullyQualifiedName: 'fqn',
      version: 1.0,
      columns: [],
      tags: cloneDeep(INITIAL_TAGS),
    };

    (APIClient.get as jest.Mock).mockImplementation((url: string) =>
      Promise.resolve({
        data: url.startsWith('/tables/')
          ? cloneDeep(serverTable)
          : { data: [], paging: { total: 0 } },
      })
    );
    patchMock().mockImplementation(
      async (_url: string, operations: Operation[]) => {
        serverTable = applyPatch(
          cloneDeep(serverTable),
          cloneDeep(operations)
        ).newDocument;

        return { data: cloneDeep(serverTable) };
      }
    );

    (DataAssetsHeader as jest.Mock).mockImplementation(
      (props: DataAssetsHeaderProps) => {
        headerProps = props;

        return null;
      }
    );
    (GenericTab as jest.Mock).mockImplementation(() => {
      context = useGenericContext<Table>();

      return null;
    });
  });

  it('does not save tags and shows the latest ones when another tag was added meanwhile', async () => {
    await renderPage();
    serverTable.tags = [INTERNAL, PII, PUBLIC, COUNTRY, EMAIL];

    await saveTags([PII, COUNTRY, EMAIL, NAME]);

    expect(patchMock()).not.toHaveBeenCalled();

    expectStaleMessage();

    await waitFor(() =>
      expect(fqns(context.data.tags)).toEqual(
        fqns([INTERNAL, PII, PUBLIC, COUNTRY, EMAIL])
      )
    );
  });

  it('does not save a tier change when another tag was added meanwhile', async () => {
    await renderPage();
    serverTable.tags = [INTERNAL, PII, PUBLIC, COUNTRY, EMAIL];

    await act(async () => {
      await headerProps.onTierUpdate({
        name: 'Tier1',
        fullyQualifiedName: 'Tier.Tier1',
        description: '',
      } as Tag);
    });

    expect(patchMock()).not.toHaveBeenCalled();

    expectStaleMessage();

    await waitFor(() =>
      expect(fqns(context.data.tags)).toEqual(
        fqns([INTERNAL, PII, PUBLIC, COUNTRY, EMAIL])
      )
    );
  });

  it('saves exactly the selected tags when only the server tag order and style differ', async () => {
    await renderPage();
    serverTable.tags = [
      { ...EMAIL, style: { color: '#ff0000' } },
      COUNTRY,
      PII,
      INTERNAL,
    ];

    await saveTags([INTERNAL, PII, COUNTRY, NAME]);

    expect(patchMock()).toHaveBeenCalledTimes(1);
    expect(fqns(serverTable.tags)).toEqual(
      fqns([INTERNAL, PII, COUNTRY, NAME])
    );
  });

  it('sends the latest version as If-Match when saving unchanged tags', async () => {
    await renderPage();

    await saveTags([PII, COUNTRY, EMAIL, NAME]);

    expect(patchMock()).toHaveBeenCalledTimes(1);
    expect(patchMock().mock.calls[0][2]?.headers?.['If-Match']).toBe('W/"1.0"');
    expect(fqns(serverTable.tags)).toEqual(fqns([PII, COUNTRY, EMAIL, NAME]));

    await waitFor(() =>
      expect(fqns(context.data.tags)).toEqual(
        fqns([PII, COUNTRY, EMAIL, NAME])
      )
    );
  });

  it('shows the stale screen message and reloads the table when the save returns 412', async () => {
    await renderPage();

    const error = {
      response: {
        status: 412,
        data: { message: 'Entity has been modified' },
      },
    };
    let readsAtPatch = 0;
    patchMock().mockImplementation(async () => {
      readsAtPatch = tableReadCount();
      serverTable.tags = [INTERNAL, PII, PUBLIC, COUNTRY, EMAIL];

      throw error;
    });

    await saveTags([PII, COUNTRY, EMAIL, NAME]);

    expect(toastMessages()).not.toContain(error);
    expect(toastMessages()).not.toContain(error.response.data.message);

    expectStaleMessage();

    await waitFor(() =>
      expect(tableReadCount()).toBeGreaterThan(readsAtPatch)
    );
    await waitFor(() =>
      expect(fqns(context.data.tags)).toContain(PUBLIC.tagFQN)
    );
  });

  it('saves an owner change without an extra read or If-Match', async () => {
    await renderPage();
    const readsBeforeSave = tableReadCount();

    await act(async () => {
      await headerProps.onOwnerUpdate?.([{ id: 'owner-1', type: 'user' }]);
    });

    expect(patchMock()).toHaveBeenCalledTimes(1);
    expect(patchMock().mock.calls[0][2]?.headers?.['If-Match']).toBeUndefined();
    expect(tableReadCount()).toBe(readsBeforeSave);
    expect(serverTable.owners).toEqual([{ id: 'owner-1', type: 'user' }]);
  });

  it('saves a display name change without an extra read or If-Match', async () => {
    await renderPage();
    const readsBeforeSave = tableReadCount();

    await act(async () => {
      await headerProps.onDisplayNameUpdate?.({
        name: 'test',
        displayName: 'New name',
      });
    });

    expect(patchMock()).toHaveBeenCalledTimes(1);
    expect(patchMock().mock.calls[0][2]?.headers?.['If-Match']).toBeUndefined();
    expect(tableReadCount()).toBe(readsBeforeSave);
    expect(serverTable.displayName).toBe('New name');
  });
});
