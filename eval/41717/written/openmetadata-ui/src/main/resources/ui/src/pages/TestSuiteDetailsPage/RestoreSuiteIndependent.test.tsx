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
import React from 'react';
import { usePermissionProvider } from '../../context/PermissionProvider/PermissionProvider';
import { OperationPermission } from '../../context/PermissionProvider/PermissionProvider.interface';
import { mockEntityPermissions } from '../../pages/DatabaseSchemaPage/mocks/DatabaseSchemaPage.mock';
import { getIngestionPipelines } from '../../rest/ingestionPipelineAPI';
import {
  addTestCasesToLogicalTestSuiteBulk,
  getListTestCaseBySearch,
  getTestSuiteByName,
  updateTestSuiteById,
} from '../../rest/testAPI';
import { renderWithQueryClient } from '../../test/unit/test-utils';
import observabilityRouterClassBase from '../../utils/ObservabilityRouterClassBase';
import { getDerivedPermissionFlags } from '../../utils/PermissionDerivation';
import TestSuiteDetailsPage from './TestSuiteDetailsPage.component';

// The page's hook now reads permissions via useEntityPermissions rather than the raw
// PermissionProvider context, so mocking that hook (instead of the old
// getEntityPermissionByFqn REST boundary) drives the page's permission-gated behavior in
// these tests — same approach as TableDetailsPageV1.test.tsx.
const mockUseEntityPermissions = jest.fn();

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

jest.mock('../../hooks/useEntityPermissions/useEntityPermissions', () => ({
  useEntityPermissions: (...args: unknown[]) =>
    mockUseEntityPermissions(...args),
}));

jest.mock('@openmetadata/ui-core-components', () => {
  const actual = jest.requireActual('@openmetadata/ui-core-components');

  return {
    ...actual,
    Button: ({
      children,
      onPress,
      onClick,
      iconLeading: _iconLeading,
      ...props
    }: {
      children?: React.ReactNode;
      onPress?: () => void;
      onClick?: () => void;
      iconLeading?: unknown;
      [key: string]: unknown;
    }) => (
      <button type="button" onClick={onPress ?? onClick} {...props}>
        {children}
      </button>
    ),
    DialogTrigger: ({
      children,
      isOpen,
      onOpenChange,
      ...props
    }: {
      children: React.ReactNode;
      isOpen?: boolean;
      onOpenChange?: (open: boolean) => void;
      [key: string]: unknown;
    }) => {
      const childArray = React.Children.toArray(children);
      const trigger = childArray[0];
      const overlay = childArray.slice(1);

      return (
        <div data-testid="dialog-trigger" {...props}>
          {React.isValidElement(trigger) &&
            React.cloneElement(
              trigger as React.ReactElement<{ onPress?: () => void }>,
              {
                onPress: () => onOpenChange?.(true),
              }
            )}
          {isOpen &&
            overlay.map((child) =>
              React.isValidElement(child)
                ? React.cloneElement(
                    child as React.ReactElement<{ isOpen?: boolean }>,
                    { isOpen: true }
                  )
                : child
            )}
        </div>
      );
    },
    Dialog: Object.assign(
      ({
        children,
        className,
        ...props
      }: {
        children: React.ReactNode;
        className?: string;
        [key: string]: unknown;
      }) => (
        <div
          aria-modal="true"
          className={className}
          data-testid="dialog"
          role="dialog"
          {...props}>
          {children}
        </div>
      ),
      {
        Content: ({
          children,
          ...contentProps
        }: {
          children: React.ReactNode;
          [key: string]: unknown;
        }) => (
          <div data-testid="dialog-content" {...contentProps}>
            {children}
          </div>
        ),
      }
    ),
    Modal: ({
      children,
      className,
      ...props
    }: {
      children: React.ReactNode;
      className?: string;
      [key: string]: unknown;
    }) => (
      <div className={className} data-testid="modal" {...props}>
        {children}
      </div>
    ),
    ModalOverlay: ({
      children,
      isOpen,
      onOpenChange: _onOpenChange,
      ...props
    }: {
      children: React.ReactNode;
      isOpen?: boolean;
      onOpenChange?: (open: boolean) => void;
      [key: string]: unknown;
    }) =>
      isOpen ? (
        <div data-testid="modal-overlay" {...props}>
          {children}
        </div>
      ) : null,
    Owner: jest.fn().mockImplementation(
      ({
        selectorContent,
      }: {
        selectorContent?: React.ReactElement<{
          onUpdate?: (owners: unknown[]) => void;
        }>;
      }) => {
        const handleUpdate = selectorContent?.props?.onUpdate;

        return (
          <div data-testid="owner-label">
            OwnerLabel.component
            <button
              data-testid="update-owner-btn"
              onClick={() =>
                handleUpdate?.([{ id: 'new-owner', type: 'user' }])
              }>
              Update Owner
            </button>
          </div>
        );
      }
    ),
  };
});

// Mock data
const mockTestSuite = {
  id: 'test-suite-id',
  name: 'test-suite',
  displayName: 'Test Suite',
  fullyQualifiedName: 'testSuiteFQN',
  description: 'Test suite description',
  owners: [{ id: 'owner-1', type: 'user', name: 'John Doe' }],
  domains: [{ id: 'domain-1', type: 'domain', name: 'Engineering' }],
  tests: [],
  deleted: false,
};

const mockTestCases = [
  {
    id: 'test-case-1',
    name: 'test_case_1',
    displayName: 'Test Case 1',
    testDefinition: { id: 'def-1', name: 'definition-1' },
    testSuite: { id: 'test-suite-id', name: 'test-suite' },
  },
  {
    id: 'test-case-2',
    name: 'test_case_2',
    displayName: 'Test Case 2',
    testDefinition: { id: 'def-2', name: 'definition-2' },
    testSuite: { id: 'test-suite-id', name: 'test-suite' },
  },
];

jest.mock('../../components/PageLayoutV1/PageLayoutV1', () => {
  return jest.fn().mockImplementation(({ children }) => <div>{children}</div>);
});
jest.mock('../../components/common/Loader/Loader', () => {
  return jest.fn().mockImplementation(() => <div>Loader.component</div>);
});
jest.mock(
  '../../components/common/HeaderBreadcrumb/HeaderBreadcrumb.component',
  () => {
    return jest
      .fn()
      .mockImplementation(() => <div>HeaderBreadcrumb.component</div>);
  }
);
jest.mock(
  '../../components/common/EntitySummaryDetails/EntitySummaryDetails',
  () => {
    return jest
      .fn()
      .mockImplementation(() => <div>EntitySummaryDetails.component</div>);
  }
);
const mockManage = jest.fn();
jest.mock(
  '../../components/common/EntityPageInfos/ManageButton/ManageButton',
  () => (props: Record<string, unknown>) => {
    mockManage(props);

    return <div>ManageButton.component</div>;
  }
);
jest.mock('../../components/common/EntityDescription/Description', () => {
  return jest.fn().mockImplementation(({ onDescriptionUpdate }) => (
    <div>
      Description.component
      <button
        data-testid="edit-description-btn"
        onClick={() => onDescriptionUpdate('Updated description')}>
        Edit Description
      </button>
    </div>
  ));
});
const mockDataQualityTab = jest.fn();
jest.mock(
  '../../components/Database/Profiler/DataQualityTab/DataQualityTab',
  () => {
    return jest.fn().mockImplementation((props) => {
      const { onTestUpdate, tableHeader } = props;
      mockDataQualityTab(props);

      return (
        <div>
          DataQualityTab.component
          {tableHeader}
          <button
            data-testid="update-test-btn"
            onClick={() =>
              onTestUpdate?.({ id: 'test-1', name: 'updated-test' })
            }>
            Update Test
          </button>
        </div>
      );
    });
  }
);
jest.mock('../../hooks/useApplicationStore', () => {
  return {
    useApplicationStore: jest
      .fn()
      .mockImplementation(() => ({ isAuthDisabled: true })),
  };
});
const mockLocationPathname = '/mock-path';
const mockNavigate = jest.fn();
jest.mock('react-router-dom', () => {
  return {
    useNavigate: jest.fn(() => mockNavigate),
  };
});

jest.mock('../../hooks/useChangeSummary', () => ({
  useChangeSummary: () => ({
    changeSummary: {},
    refetch: jest.fn(),
  }),
}));

jest.mock('../../hooks/useFqn', () => ({
  useFqn: jest.fn(() => ({ fqn: 'testSuiteFQN' })),
}));

jest.mock('../../hooks/useCustomLocation/useCustomLocation', () => ({
  __esModule: true,
  default: () => ({
    pathname: mockLocationPathname,
  }),
}));


const mockPut = jest.fn();
jest.mock('../../rest/axiosClient', () => ({
  __esModule: true,
  default: {
    get: jest.fn().mockResolvedValue({ data: { data: [], paging: {} } }),
    post: jest.fn().mockResolvedValue({ data: {} }),
    patch: jest.fn().mockResolvedValue({ data: {} }),
    delete: jest.fn().mockResolvedValue({ data: {} }),
    put: (...args: unknown[]) => mockPut(...args),
  },
}));
// Reads are stubbed; the restore goes through the real function to axios.
jest.mock('../../rest/testAPI', () => ({
  ...jest.requireActual('../../rest/testAPI'),
  getTestSuiteByName: jest.fn(),
  getListTestCaseBySearch: jest.fn(),
}));
jest.mock('../../context/PermissionProvider/PermissionProvider');
jest.mock('../../components/common/DomainLabel/DomainLabel.component', () => {
  return {
    DomainLabel: jest.fn().mockImplementation(({ onUpdate }) => (
      <div>
        DomainLabel.component
        <button
          data-testid="update-domain-btn"
          onClick={() => onUpdate?.({ id: 'new-domain', type: 'domain' })}>
          Update Domain
        </button>
      </div>
    )),
  };
});
jest.mock('../../rest/ingestionPipelineAPI');
jest.mock('../../components/common/TabsLabel/TabsLabel.component', () => {
  return jest.fn().mockImplementation(({ id, name }) => (
    <div className="w-full tabs-label-container" data-testid={id}>
      <div className="d-flex justify-between gap-2">{name}</div>
    </div>
  ));
});

jest.mock('../../hooks/useEntityRules', () => ({
  useEntityRules: jest.fn().mockImplementation(() => ({
    entityRules: {
      canAddMultipleUserOwners: true,
      canAddMultipleTeamOwner: true,
      canAddMultipleDomains: true,
    },
  })),
}));

jest.mock(
  '../../components/DataQuality/AddTestCaseList/AddTestCaseList.component',
  () => ({
    AddTestCaseList: jest.fn(
      (props: {
        onSubmit: (payload: {
          selectAll: boolean;
          includeIds: string[];
          excludeIds: string[];
        }) => void | Promise<void>;
        onCancel?: () => void;
      }) => {
        const { onSubmit, onCancel } = props;

        const MockAddTestCaseListPanel = () => {
          const [filtersApplied, setFiltersApplied] = React.useState(false);

          return (
            <div data-testid="add-test-case-list">
              AddTestCaseList.component
              <button
                data-testid="mock-apply-test-case-filters"
                type="button"
                onClick={() => setFiltersApplied(true)}>
                Mock apply filters
              </button>
              {filtersApplied ? (
                <span data-testid="mock-filters-applied">Filters applied</span>
              ) : null}
              <button
                data-testid="submit-bulk-partial-single-id"
                type="button"
                onClick={() =>
                  onSubmit({
                    selectAll: false,
                    includeIds: ['test-case-1'],
                    excludeIds: [],
                  })
                }>
                Submit IDs mode (single)
              </button>
              <button
                data-testid="submit-bulk-select-all"
                type="button"
                onClick={() =>
                  onSubmit({
                    selectAll: true,
                    includeIds: [],
                    excludeIds: [],
                  })
                }>
                Submit All mode
              </button>
              <button
                data-testid="submit-bulk-select-all-with-excludes"
                type="button"
                onClick={() =>
                  onSubmit({
                    selectAll: true,
                    includeIds: [],
                    excludeIds: ['test-case-1', 'test-case-2'],
                  })
                }>
                Submit All mode with excludes
              </button>
              <button
                data-testid="cancel-test-cases-btn"
                type="button"
                onClick={onCancel}>
                Cancel
              </button>
            </div>
          );
        };

        return <MockAddTestCaseListPanel />;
      }
    ),
  })
);

jest.mock(
  '../../components/DataQuality/TestSuite/TestSuitePipelineTab/TestSuitePipelineTab.component',
  () => ({
    __esModule: true,
    default: jest
      .fn()
      .mockImplementation(() => (
        <div data-testid="test-suite-pipeline-tab">
          TestSuitePipelineTab.component
        </div>
      )),
  })
);

jest.mock(
  '../../components/Entity/EntityExportModalProvider/EntityExportModalProvider.component',
  () => ({
    useEntityExportModalProvider: jest.fn(() => ({
      showModal: jest.fn(),
    })),
  })
);

const mockError = jest.fn();
jest.mock('../../utils/ToastUtils', () => ({
  showErrorToast: (...args: unknown[]) => mockError(...args),
  showSuccessToast: jest.fn(),
}));


describe('restoring a deleted test suite', () => {
  const SUITE = {
    id: 'suite-id',
    name: 'bundle',
    displayName: 'Bundle',
    fullyQualifiedName: 'bundle',
    description: '',
    owners: [],
    domains: [],
    tests: [],
  };
  let isDeleted: boolean;

  const open = async (permissions: Partial<OperationPermission>) => {
    setMockPermissions(permissions);
    await act(async () => {
      renderWithQueryClient(<TestSuiteDetailsPage />);
    });
    await waitFor(() => expect(mockManage).toHaveBeenCalled());
  };
  const menu = () => mockManage.mock.calls[mockManage.mock.calls.length - 1][0];
  const EDITOR = { ViewAll: true, EditAll: true, Delete: true };

  beforeEach(() => {
    jest.clearAllMocks();
    (usePermissionProvider as jest.Mock).mockReturnValue({ permissions: {} });
    isDeleted = true;
    (getTestSuiteByName as jest.Mock).mockImplementation(async () => ({
      ...SUITE,
      deleted: isDeleted,
    }));
    (getListTestCaseBySearch as jest.Mock).mockResolvedValue({
      data: [],
      paging: { total: 0 },
    });
    (getIngestionPipelines as jest.Mock).mockResolvedValue({
      data: [],
      paging: { total: 0 },
    });
    mockPut.mockImplementation(async () => {
      isDeleted = false;

      return { data: { ...SUITE, deleted: false } };
    });
  });

  it('asks the server to restore the suite and shows it as not deleted', async () => {
    await open(EDITOR);

    expect(menu().deleted).toBe(true);
    expect(menu().canRestore).toBe(true);

    let isRestored: unknown;
    await act(async () => {
      isRestored = await menu().onRestoreEntity?.();
    });

    expect(mockPut).toHaveBeenCalledTimes(1);
    expect(mockPut.mock.calls[0].slice(0, 2)).toEqual([
      '/dataQuality/testSuites/restore',
      { id: 'suite-id' },
    ]);
    // The confirmation dialog of the menu closes only on `true`.
    expect(isRestored).toBe(true);
    await waitFor(() => expect(menu().deleted).toBeFalsy());
  });

  it('reports a failed restore and keeps the suite deleted', async () => {
    mockPut.mockRejectedValue(new Error('restore failed'));
    await open(EDITOR);

    let isRestored: unknown;
    await act(async () => {
      isRestored = await Promise.resolve(menu().onRestoreEntity?.()).catch(
        () => false
      );
    });

    expect(mockPut).toHaveBeenCalledTimes(1);
    expect(mockError).toHaveBeenCalled();
    expect(isRestored).not.toBe(true);
    expect(menu().deleted).toBe(true);
  });

  it('does not offer the restore to a user who may only view', async () => {
    await open({ ViewAll: true });

    expect(menu().canRestore).toBeFalsy();
  });
});
