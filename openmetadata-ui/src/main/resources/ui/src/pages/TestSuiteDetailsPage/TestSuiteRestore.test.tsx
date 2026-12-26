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
import { fireEvent, screen, waitFor } from '@testing-library/react';
import { ReactNode } from 'react';
import TestSuiteDetail from '../../components/observability/TestSuiteDetail/TestSuiteDetail';
import { OperationPermission } from '../../context/PermissionProvider/PermissionProvider.interface';
import APIClient from '../../rest/axiosClient';
import { renderWithQueryClient } from '../../test/unit/test-utils';
import { getDerivedPermissionFlags } from '../../utils/PermissionDerivation';
import { showErrorToast, showSuccessToast } from '../../utils/ToastUtils';
import TestSuiteDetailsPage from './TestSuiteDetailsPage.component';

const mockUseEntityPermissions = jest.fn();

jest.mock('../../hooks/useEntityPermissions/useEntityPermissions', () => ({
  useEntityPermissions: (...args: unknown[]) =>
    mockUseEntityPermissions(...args),
}));

jest.mock('../../rest/axiosClient', () => ({
  __esModule: true,
  default: {
    get: jest.fn(),
    put: jest.fn(),
    post: jest.fn(),
    patch: jest.fn(),
    delete: jest.fn(),
  },
}));

jest.mock('../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
  showSuccessToast: jest.fn(),
}));

jest.mock('@openmetadata/ui-core-components', () => ({
  ...jest.requireActual('@openmetadata/ui-core-components'),
  Owner: ({ owners }: { owners?: { name: string }[] }) => (
    <div data-testid="owner-names">
      {owners?.map((owner) => owner.name).join(',')}
    </div>
  ),
}));

jest.mock('../../components/common/DomainLabel/DomainLabel.component', () => ({
  DomainLabel: ({ domains }: { domains?: { name: string }[] }) => (
    <div data-testid="domain-names">
      {domains?.map((domain) => domain.name).join(',')}
    </div>
  ),
}));

jest.mock(
  '../../components/Database/Profiler/DataQualityTab/DataQualityTab',
  () => ({
    __esModule: true,
    default: ({
      removeFromTestSuite,
    }: {
      removeFromTestSuite?: { testSuite?: { deleted?: boolean } };
    }) => (
      <div
        data-deleted={String(removeFromTestSuite?.testSuite?.deleted)}
        data-testid="data-quality-tab"
      />
    ),
  })
);

jest.mock(
  '../../components/DataQuality/TestSuite/TestSuitePipelineTab/TestSuitePipelineTab.component',
  () => ({ __esModule: true, default: () => null })
);
jest.mock(
  '../../components/DataQuality/AddTestCaseList/AddTestCaseList.component',
  () => ({ AddTestCaseList: () => null })
);
jest.mock('../../components/common/EntityDescription/Description', () => ({
  __esModule: true,
  default: () => null,
}));
jest.mock(
  '../../components/common/UserTeamSelectableList/UserTeamSelectableList.component',
  () => ({ UserTeamSelectableList: () => null })
);
jest.mock('../../components/common/CopyButton/CopyButton', () => ({
  __esModule: true,
  default: () => null,
}));
jest.mock(
  '../../components/Learning/LearningIcon/LearningIcon.component',
  () => ({ LearningIcon: () => null })
);
jest.mock(
  '../../components/common/HeaderBreadcrumb/HeaderBreadcrumb.component',
  () => ({ __esModule: true, default: () => null })
);
jest.mock('../../components/common/DocumentTitle/DocumentTitle', () => ({
  __esModule: true,
  default: () => null,
}));
jest.mock('../../components/PageLayoutV1/PageLayoutV1', () => ({
  __esModule: true,
  default: ({ children }: { children?: ReactNode }) => <div>{children}</div>,
}));
jest.mock('../../components/common/Loader/Loader', () => ({
  __esModule: true,
  default: () => <div data-testid="loader" />,
}));
jest.mock('../../components/common/DeleteWidget/DeleteEntityModal', () => ({
  __esModule: true,
  default: () => null,
}));
jest.mock('../../components/common/DeleteModal/DeleteModal', () => ({
  __esModule: true,
  default: () => null,
}));
jest.mock('../../context/AsyncDeleteProvider/AsyncDeleteProvider', () => ({
  useAsyncDeleteProvider: () => ({
    handleOnAsyncEntityDeleteConfirm: jest.fn(),
  }),
}));
jest.mock('../../context/PermissionProvider/PermissionProvider', () => ({
  usePermissionProvider: () => ({ permissions: {} }),
}));
jest.mock('../../hooks/useChangeSummary', () => ({
  useChangeSummary: () => ({ changeSummary: {}, refetch: jest.fn() }),
}));
jest.mock('../../hooks/useFqn', () => ({
  useFqn: () => ({ fqn: 'testSuiteFQN' }),
}));
jest.mock('../../hooks/useEntityRules', () => ({
  useEntityRules: () => ({
    entityRules: {
      canAddMultipleDomains: true,
      canAddMultipleUserOwners: true,
      canAddMultipleTeamOwner: true,
    },
  }),
}));
jest.mock('../../hooks/useCustomLocation/useCustomLocation', () => ({
  __esModule: true,
  default: () => ({ pathname: '/test-suites/testSuiteFQN', search: '' }),
}));
jest.mock('react-router-dom', () => ({
  useNavigate: () => jest.fn(),
}));
jest.mock(
  '../../components/Entity/EntityExportModalProvider/EntityExportModalProvider.component',
  () => ({
    useEntityExportModalProvider: () => ({ showModal: jest.fn() }),
  })
);
jest.mock('../../utils/TestCaseUtils', () => ({
  ExtraTestCaseDropdownOptions: () => [],
}));

const RESTORE_URL = '/dataQuality/testSuites/restore';

const deletedSuite = {
  id: 'test-suite-id',
  name: 'test-suite',
  displayName: 'Test Suite',
  fullyQualifiedName: 'testSuiteFQN',
  description: 'Test suite description',
  owners: [
    { id: 'owner-1', type: 'user', name: 'Alice' },
    { id: 'owner-2', type: 'team', name: 'Data Team' },
  ],
  domains: [
    { id: 'domain-1', type: 'domain', name: 'Engineering' },
    { id: 'domain-2', type: 'domain', name: 'Finance' },
  ],
  tests: [],
  deleted: true,
};

const mockGet = APIClient.get as jest.Mock;
const mockPut = APIClient.put as jest.Mock;

let isSuiteDeleted = true;

const setPermissions = (overrides: Partial<OperationPermission>) => {
  const permissions = overrides as OperationPermission;
  mockUseEntityPermissions.mockReturnValue({
    permissions,
    isLoading: false,
    error: null,
    refresh: jest.fn(),
    ...getDerivedPermissionFlags(permissions, false),
  });
};

const pipelineCountRequests = () =>
  mockGet.mock.calls.filter(([url]) => url === '/services/ingestionPipelines')
    .length;

const openRestoreMenuItem = async () => {
  fireEvent.click(await screen.findByTestId('manage-button'));
  fireEvent.click(await screen.findByTestId('restore-button'));
};

const confirmRestore = async () => {
  await openRestoreMenuItem();
  await waitFor(() =>
    expect(screen.queryByTestId('restore-modal-body')).toBeInTheDocument()
  );
  fireEvent.click(screen.getByRole('button', { name: 'label.restore' }));
};

const expectSingleRestoreRequest = async () => {
  await waitFor(() => expect(mockPut).toHaveBeenCalledTimes(1));

  expect(mockPut.mock.calls[0].slice(0, 2)).toEqual([
    RESTORE_URL,
    { id: 'test-suite-id' },
  ]);
};

const expectRestoredScreen = async () => {
  await waitFor(() => expect(showSuccessToast).toHaveBeenCalled());
  await waitFor(() =>
    expect(
      screen.queryByTestId('restore-modal-body')
    ).not.toBeInTheDocument()
  );
  await waitFor(() =>
    expect(screen.getByTestId('data-quality-tab')).toHaveAttribute(
      'data-deleted',
      'false'
    )
  );

  expect(screen.getByTestId('entity-header-display-name')).toHaveTextContent(
    'Test Suite'
  );
  expect(screen.getByTestId('owner-names')).toHaveTextContent(
    'Alice,Data Team'
  );
  expect(screen.getByTestId('domain-names')).toHaveTextContent(
    'Engineering,Finance'
  );

  fireEvent.click(screen.getByTestId('manage-button'));

  expect(await screen.findByTestId('delete-button')).toBeInTheDocument();
  expect(screen.queryByTestId('restore-button')).not.toBeInTheDocument();
};

const expectFailedRestoreScreen = async () => {
  await waitFor(() => expect(showErrorToast).toHaveBeenCalled());

  expect(screen.getByTestId('restore-modal-body')).toBeInTheDocument();
  expect(screen.getByTestId('data-quality-tab')).toHaveAttribute(
    'data-deleted',
    'true'
  );
  expect(showSuccessToast).not.toHaveBeenCalled();
};

describe('Restoring a soft-deleted test suite', () => {
  beforeEach(() => {
    jest.clearAllMocks();
    isSuiteDeleted = true;
    setPermissions({
      ViewAll: true,
      ViewBasic: true,
      EditAll: true,
      Delete: true,
    });
    mockGet.mockImplementation(async (url: string) => {
      if (url.startsWith('/dataQuality/testSuites/name/')) {
        return { data: { ...deletedSuite, deleted: isSuiteDeleted } };
      }

      return { data: { data: [], paging: { total: 0 } } };
    });
    mockPut.mockImplementation(async () => {
      isSuiteDeleted = false;

      return {
        data: {
          id: 'test-suite-id',
          name: 'test-suite',
          fullyQualifiedName: 'testSuiteFQN',
          deleted: false,
        },
      };
    });
  });

  it('should send the restore request from the default details page', async () => {
    renderWithQueryClient(<TestSuiteDetailsPage />);

    await confirmRestore();

    await expectSingleRestoreRequest();
  });

  it('should send the restore request from the observability details page', async () => {
    renderWithQueryClient(<TestSuiteDetail />);

    await confirmRestore();

    await expectSingleRestoreRequest();
  });

  it('should show the default details page as not deleted after a successful restore', async () => {
    renderWithQueryClient(<TestSuiteDetailsPage />);
    await waitFor(() => expect(pipelineCountRequests()).toBe(1));

    await confirmRestore();

    await expectRestoredScreen();
    await waitFor(() => expect(pipelineCountRequests()).toBeGreaterThan(1));
  });

  it('should show the observability details page as not deleted after a successful restore', async () => {
    renderWithQueryClient(<TestSuiteDetail />);
    await waitFor(() => expect(pipelineCountRequests()).toBe(1));

    await confirmRestore();

    await expectRestoredScreen();
    await waitFor(() => expect(pipelineCountRequests()).toBeGreaterThan(1));
  });

  it('should report a failed restore on the default details page and keep the suite deleted', async () => {
    mockPut.mockRejectedValue(new Error('restore failed'));
    renderWithQueryClient(<TestSuiteDetailsPage />);

    await confirmRestore();

    await expectFailedRestoreScreen();
  });

  it('should report a failed restore on the observability details page and keep the suite deleted', async () => {
    mockPut.mockRejectedValue(new Error('restore failed'));
    renderWithQueryClient(<TestSuiteDetail />);

    await confirmRestore();

    await expectFailedRestoreScreen();
  });

  it('should not let a user without EditAll restore from the default details page', async () => {
    setPermissions({
      ViewAll: true,
      ViewBasic: true,
      EditAll: false,
      EditDisplayName: true,
      Delete: true,
    });
    renderWithQueryClient(<TestSuiteDetailsPage />);

    await openRestoreMenuItem();

    expect(
      screen.queryByTestId('restore-modal-body')
    ).not.toBeInTheDocument();
    expect(mockPut).not.toHaveBeenCalled();
  });

  it('should not let a user without EditAll restore from the observability details page', async () => {
    setPermissions({
      ViewAll: true,
      ViewBasic: true,
      EditAll: false,
      EditDisplayName: true,
      Delete: true,
    });
    renderWithQueryClient(<TestSuiteDetail />);

    await openRestoreMenuItem();

    expect(
      screen.queryByTestId('restore-modal-body')
    ).not.toBeInTheDocument();
    expect(mockPut).not.toHaveBeenCalled();
  });
});
