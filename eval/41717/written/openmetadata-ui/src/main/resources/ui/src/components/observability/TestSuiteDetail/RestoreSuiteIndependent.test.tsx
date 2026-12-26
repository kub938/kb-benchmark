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

/* eslint-disable @typescript-eslint/no-explicit-any */
import { act, waitFor } from '@testing-library/react';
import { ReactNode } from 'react';
import { OperationPermission } from '../../../context/PermissionProvider/PermissionProvider.interface';
import { getIngestionPipelines } from '../../../rest/ingestionPipelineAPI';
import {
  getListTestCaseBySearch,
  getTestSuiteByName,
} from '../../../rest/testAPI';
import { renderWithQueryClient } from '../../../test/unit/test-utils';
import { getDerivedPermissionFlags } from '../../../utils/PermissionDerivation';
import TestSuiteDetail from './TestSuiteDetail';

const mockManage = jest.fn();
const mockNavigate = jest.fn();
const mockDataQualityTab = jest.fn();

jest.mock('react-i18next', () => ({
  useTranslation: () => ({
    t: (key: string, options?: any) =>
      options?.entity ? `${key}:${options.entity}` : key,
  }),
}));

jest.mock('react-router-dom', () => ({
  useNavigate: () => mockNavigate,
}));


const mockUseEntityPermissions = jest.fn();
const setMockPermissions = (overrides: Partial<OperationPermission>) => {
  const permissions = overrides as OperationPermission;
  mockUseEntityPermissions.mockReturnValue({
    permissions,
    isLoading: false,
    error: null,
    refresh: jest.fn(),
    ...getDerivedPermissionFlags(permissions, false),
  });
};
jest.mock('hooks/useEntityPermissions/useEntityPermissions', () => ({
  useEntityPermissions: () => mockUseEntityPermissions(),
}));
jest.mock('rest/ingestionPipelineAPI');
jest.mock('context/PermissionProvider/PermissionProvider', () => ({
  usePermissionProvider: () => ({ permissions: {} }),
}));
jest.mock('hooks/useChangeSummary', () => ({
  useChangeSummary: () => ({ changeSummary: {}, refetch: jest.fn() }),
}));
jest.mock('hooks/useFqn', () => ({ useFqn: () => ({ fqn: 'bundle' }) }));
jest.mock('hooks/useEntityRules', () => ({
  useEntityRules: () => ({ entityRules: {} }),
}));
jest.mock(
  'components/Entity/EntityExportModalProvider/EntityExportModalProvider.component',
  () => ({ useEntityExportModalProvider: () => ({ showModal: jest.fn() }) })
);
jest.mock('hooks/useCustomLocation/useCustomLocation', () => ({
  __esModule: true,
  default: () => ({ pathname: '/test-suites/bundle', search: '' }),
}));
jest.mock('utils/TestCaseUtils', () => ({
  ExtraTestCaseDropdownOptions: jest.fn().mockReturnValue([]),
}));
const mockError = jest.fn();
jest.mock('utils/ToastUtils', () => ({
  showErrorToast: (...args: unknown[]) => mockError(...args),
  showSuccessToast: jest.fn(),
}));

const mockPut = jest.fn();
jest.mock('rest/axiosClient', () => ({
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
jest.mock('rest/testAPI', () => ({
  ...jest.requireActual('rest/testAPI'),
  getTestSuiteByName: jest.fn(),
  getListTestCaseBySearch: jest.fn(),
}));

jest.mock('components/PageLayoutV1/PageLayoutV1', () => ({
  __esModule: true,
  default: ({ children }: { children?: ReactNode }) => (
    <div data-testid="page-layout-v1">{children}</div>
  ),
}));

jest.mock('components/common/DocumentTitle/DocumentTitle', () => ({
  __esModule: true,
  default: jest.fn(() => null),
}));

jest.mock('components/common/Loader/Loader', () => ({
  __esModule: true,
  default: () => <div data-testid="loader">Loader</div>,
}));

jest.mock(
  'components/common/HeaderBreadcrumb/HeaderBreadcrumb.component',
  () => ({
    __esModule: true,
    default: ({ items }: any) => (
      <div
        data-first-item-icon={String(Boolean(items[0]?.icon))}
        data-item-count={items.length}
        data-testid="header-breadcrumb">
        breadcrumb
      </div>
    ),
  })
);

jest.mock('hooks/useClipBoard', () => ({
  useClipboard: () => ({
    onCopyToClipBoard: jest.fn(),
    hasCopied: false,
  }),
}));

jest.mock(
  'components/common/EntityPageInfos/ManageButton/ManageButton',
  () => ({
    __esModule: true,
    default: (props: any) => {
      mockManage(props);

      return <div data-testid="manage-button">manage-button</div>;
    },
  })
);

jest.mock('components/common/DomainLabel/DomainLabel.component', () => ({
  DomainLabel: () => <div data-testid="domain-label">domain-label</div>,
}));

jest.mock('@openmetadata/ui-core-components', () => {
  const React = jest.requireActual<typeof import('react')>('react');
  const TabsCtx = React.createContext<((key: string) => void) | undefined>(
    undefined
  );

  const Box = ({ children, ...props }: any) => <div {...props}>{children}</div>;
  const Button = ({ children, onPress, onClick, ...props }: any) => (
    <button onClick={onPress ?? onClick} {...props}>
      {children}
    </button>
  );
  const ButtonUtility = ({
    icon: _icon,
    size: _size,
    tooltip,
    ...props
  }: any) => <button aria-label={tooltip} {...props} />;
  const Dialog = Object.assign(
    ({ children }: any) => <div role="dialog">{children}</div>,
    { Content: ({ children }: any) => <div>{children}</div> }
  );
  const DialogTrigger = ({ children }: any) => <div>{children}</div>;
  const CloseButton = ({ label, onPress }: any) => (
    <button aria-label={label} onClick={onPress} />
  );
  const Input = ({
    'aria-label': ariaLabel,
    inputDataTestId,
    onChange,
    placeholder,
    trailingSlot,
    value,
  }: any) => (
    <>
      <input
        aria-label={ariaLabel}
        data-testid={inputDataTestId}
        placeholder={placeholder}
        value={value}
        onChange={(event) => onChange?.(event.target.value)}
      />
      {trailingSlot}
    </>
  );
  const Modal = ({ children }: any) => <div>{children}</div>;
  const ModalOverlay = ({ children }: any) => <div>{children}</div>;
  const Owner = () => <div data-testid="owner-label">owner-label</div>;
  const TabsList = ({ children }: any) => <div role="tablist">{children}</div>;
  const TabsItem = ({ children, id, label }: any) => {
    const onSelectionChange = React.useContext(TabsCtx);

    return (
      <button role="tab" onClick={() => onSelectionChange?.(id)}>
        {label ?? children}
      </button>
    );
  };
  const TabsPanel = ({ children }: any) => (
    <div role="tabpanel">{children}</div>
  );
  const Tabs = Object.assign(
    ({ children, onSelectionChange, ...props }: any) => (
      <TabsCtx.Provider value={onSelectionChange}>
        <div data-testid="tabs" {...props}>
          {children}
        </div>
      </TabsCtx.Provider>
    ),
    { List: TabsList, Item: TabsItem, Panel: TabsPanel }
  );
  const Tooltip = ({ children, title }: any) => (
    <div title={title}>{children}</div>
  );
  const Typography = ({ children, as: As = 'span', ...props }: any) => (
    <As {...props}>{children}</As>
  );

  return {
    EmptyPlaceholder: jest.requireActual('@openmetadata/ui-core-components')
      .EmptyPlaceholder,
    Box,
    Button,
    ButtonUtility,
    CloseButton,
    Dialog,
    DialogTrigger,
    FeaturedIcon: jest.requireActual('@openmetadata/ui-core-components')
      .FeaturedIcon,
    Input,
    Modal,
    ModalOverlay,
    Owner,
    PageLayout: jest.requireActual('@openmetadata/ui-core-components')
      .PageLayout,
    Tabs,
    Tooltip,
    Typography,
  };
});

jest.mock('components/common/EntityDescription/Description', () => ({
  __esModule: true,
  default: () => <div data-testid="description-v1">description</div>,
}));

jest.mock('components/Database/Profiler/DataQualityTab/DataQualityTab', () => ({
  __esModule: true,
  default: (props: any) => {
    mockDataQualityTab(props);

    return (
      <div data-testid="data-quality-tab">
        data-quality-tab
        {props.tableHeader}
      </div>
    );
  },
}));

jest.mock(
  'components/DataQuality/TestSuite/TestSuitePipelineTab/TestSuitePipelineTab.component',
  () => ({
    __esModule: true,
    default: ({
      deleted,
      onPipelinesChange,
    }: {
      deleted?: boolean;
      onPipelinesChange?: (total: number) => void;
    }) => (
      <button
        data-deleted={String(deleted)}
        data-testid="pipeline-tab-body"
        onClick={() => onPipelinesChange?.(3)}>
        pipeline-tab
      </button>
    ),
  })
);

jest.mock(
  'components/DataQuality/AddTestCaseList/AddTestCaseList.component',
  () => ({
    AddTestCaseList: () => (
      <div data-testid="add-test-case-list">add-test-case-list</div>
    ),
  })
);

jest.mock('utils/ObservabilityRouterClassBase', () => ({
  __esModule: true,
  default: {
    getTestSuitePath: jest.fn().mockReturnValue('/suite'),
    getDataQualityPagePath: jest.fn().mockReturnValue('/dq-path'),
  },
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
      renderWithQueryClient(<TestSuiteDetail />);
    });
    await waitFor(() => expect(mockManage).toHaveBeenCalled());
  };
  const menu = () => mockManage.mock.calls[mockManage.mock.calls.length - 1][0];
  const EDITOR = { ViewAll: true, EditAll: true, Delete: true };

  beforeEach(() => {
    jest.clearAllMocks();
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
