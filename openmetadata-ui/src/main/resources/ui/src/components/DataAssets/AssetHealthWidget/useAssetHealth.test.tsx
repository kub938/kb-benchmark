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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { renderHook, waitFor } from '@testing-library/react';
import { AxiosError } from 'axios';
import { ReactNode } from 'react';
import { Table } from '../../../generated/entity/data/table';
import {
  IngestionPipeline,
  PipelineState,
} from '../../../generated/entity/services/ingestionPipelines/ingestionPipeline';
import {
  Severities,
  TestCaseResolutionStatusTypes,
} from '../../../generated/tests/testCaseResolutionStatus';
import APIClient from '../../../rest/axiosClient';
import { getContractByEntityId } from '../../../rest/contractAPI';
import { getListTestCaseIncidentStatus } from '../../../rest/incidentManagerAPI';
import { getTestCaseExecutionSummary } from '../../../rest/testAPI';
import { t } from '../../../utils/i18next/LocalUtil';
import { OPEN_INCIDENT_STATUSES } from '../../DataQuality/DataQualityIndicator/DataQualityIndicator.utils';
import {
  AssetHealthCTAType,
  AssetHealthTone,
} from './AssetHealthWidget.interface';
import { getAssetHealthHeader } from './AssetHealthWidget.utils';
import { useAssetHealth } from './useAssetHealth';

jest.mock('../../../rest/contractAPI', () => ({
  getContractByEntityId: jest.fn().mockResolvedValue({}),
}));

jest.mock('../../../rest/incidentManagerAPI', () => ({
  getListTestCaseIncidentStatus: jest
    .fn()
    .mockResolvedValue({ data: [], paging: { total: 0 } }),
}));

jest.mock('../../../rest/axiosClient', () => ({
  __esModule: true,
  default: { get: jest.fn() },
}));

jest.mock('../../../rest/testAPI', () => ({
  getTestCaseExecutionSummary: jest.fn().mockResolvedValue({}),
}));

const TABLE = {
  id: 'table-id',
  name: 'dim_address',
  fullyQualifiedName: 'sample_data.ecommerce_db.shopify.dim_address',
  testSuite: { id: 'test-suite-id', type: 'testSuite' },
  service: {
    id: 'service-id',
    type: 'databaseService',
    fullyQualifiedName: 'sample_data',
  },
} as Table;

const ASSET_HEALTH_APIS = [
  getContractByEntityId,
  getListTestCaseIncidentStatus,
  getTestCaseExecutionSummary,
];

// Answers like the list endpoint: honours `limit`, the `after` cursor and `fields`.
const servePipelines = (pipelines: IngestionPipeline[]) => {
  (APIClient.get as jest.Mock).mockImplementation(
    async (
      _url: string,
      {
        params,
      }: { params: { limit?: number; after?: string; fields?: string } }
    ) => {
      const start = Number(params.after ?? 0);
      const end = start + (params.limit ?? 10);
      const withStatuses = params.fields?.includes('pipelineStatuses');

      return {
        data: {
          data: pipelines
            .slice(start, end)
            .map((pipeline) =>
              withStatuses
                ? pipeline
                : { ...pipeline, pipelineStatuses: undefined }
            ),
          paging: {
            total: pipelines.length,
            after: end < pipelines.length ? String(end) : undefined,
          },
        },
      };
    }
  );
};

// Each run is given in the order it happened; a pipeline with none has never run.
const buildPipeline = (name: string, ...states: PipelineState[]) =>
  ({
    name,
    pipelineStatuses: states.map((pipelineState, index) => ({
      pipelineState,
      startDate: index + 1,
    })),
  } as IngestionPipeline);

const createWrapper = () => {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });

  return ({ children }: { children: ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
};

const renderAssetHealth = async (pipelines: IngestionPipeline[]) => {
  servePipelines(pipelines);
  const { result } = renderHook(() => useAssetHealth(TABLE), {
    wrapper: createWrapper(),
  });

  await waitFor(() => expect(result.current.isLoading).toBe(false));

  return result.current;
};

describe('useAssetHealth', () => {
  beforeEach(() => {
    jest.clearAllMocks();
    servePipelines([]);
  });

  it('fetches every health signal for a real table', async () => {
    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    ASSET_HEALTH_APIS.forEach((api) => expect(api).toHaveBeenCalled());

    expect(APIClient.get).toHaveBeenCalledWith(
      '/services/ingestionPipelines',
      expect.anything()
    );
  });

  it('shows Failed when the second metadata pipeline failed and the first succeeded', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Success),
      buildPipeline('b', PipelineState.Failed),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.failed'));
    expect(rows[0].tone).toBe(AssetHealthTone.Error);
    expect(getAssetHealthHeader(rows).labelKey).not.toBe('label.all-clear');
  });

  it('shows the result of another pipeline when the first one has never run', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a'),
      buildPipeline('b', PipelineState.Success),
    ]);

    expect(rows[0].cta).toBeUndefined();
    expect(rows[0].badgeLabel).toBe(t('label.healthy'));
  });

  it('ranks a failed pipeline above partial success and success', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Success),
      buildPipeline('b', PipelineState.PartialSuccess),
      buildPipeline('c', PipelineState.Failed),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.failed'));
    expect(rows[0].tone).toBe(AssetHealthTone.Error);
  });

  it('ranks a partially successful pipeline above running and success', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Running),
      buildPipeline('b', PipelineState.PartialSuccess),
      buildPipeline('c', PipelineState.Success),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.partial-success'));
    expect(rows[0].tone).toBe(AssetHealthTone.Warning);
  });

  it('ranks a stopped pipeline above queued and success', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Success),
      buildPipeline('b', PipelineState.Queued),
      buildPipeline('c', PipelineState.Stopped),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.paused'));
    expect(rows[0].tone).toBe(AssetHealthTone.Warning);
  });

  it('ranks a running pipeline above a successful one', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Success),
      buildPipeline('b', PipelineState.Running),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.running'));
    expect(rows[0].tone).toBe(AssetHealthTone.Info);
  });

  it('judges each of several pipelines by its latest run only', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Success),
      buildPipeline('b', PipelineState.Failed, PipelineState.Success),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.healthy'));
    expect(rows[0].tone).toBe(AssetHealthTone.Success);
  });

  it('finds a failed pipeline beyond the first hundred', async () => {
    const successful = Array.from({ length: 100 }, (_, index) =>
      buildPipeline(`pipeline-${index}`, PipelineState.Success)
    );

    const { rows } = await renderAssetHealth([
      ...successful,
      buildPipeline('pipeline-100', PipelineState.Failed),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.failed'));
    expect(rows[0].tone).toBe(AssetHealthTone.Error);
  });

  it('asks to link a pipeline when the service has none', async () => {
    const { rows, isError } = await renderAssetHealth([]);

    expect(isError).toBe(false);
    expect(rows[0].cta?.type).toBe(AssetHealthCTAType.LinkPipeline);
  });

  it('asks to link a pipeline when none of several pipelines has run', async () => {
    const { rows, isError } = await renderAssetHealth([
      buildPipeline('a'),
      buildPipeline('b'),
    ]);

    expect(isError).toBe(false);
    expect(rows[0].cta?.type).toBe(AssetHealthCTAType.LinkPipeline);
  });

  it('shows the latest run of a single pipeline that failed before', async () => {
    const { rows } = await renderAssetHealth([
      buildPipeline('a', PipelineState.Failed, PipelineState.Success),
    ]);

    expect(rows[0].badgeLabel).toBe(t('label.healthy'));
    expect(rows[0].tone).toBe(AssetHealthTone.Success);
  });

  it('filters the incident listing to open statuses so resolved history cannot fill the page', async () => {
    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    expect(getListTestCaseIncidentStatus).toHaveBeenCalledWith(
      expect.objectContaining({
        latest: true,
        originEntityFQN: TABLE.fullyQualifiedName,
        testCaseResolutionStatusType: OPEN_INCIDENT_STATUSES,
      })
    );
  });

  it('badges the data observability row with the open-incident count from paging.total', async () => {
    // paging.total (27) exceeds the single record on the fetched page: the badge must
    // show the true open count, not the page length, and never "No anomalies".
    (getListTestCaseIncidentStatus as jest.Mock).mockResolvedValueOnce({
      data: [
        {
          testCaseResolutionStatusType: TestCaseResolutionStatusTypes.New,
          severity: Severities.Severity4,
        },
      ],
      paging: { total: 27 },
    });

    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    const observabilityRow = result.current.rows[2];

    expect(observabilityRow.tone).toBe(AssetHealthTone.Warning);
    expect(observabilityRow.badgeLabel).toBe(
      t('message.count-anomaly', { count: 27 })
    );
  });

  it('shows No anomalies only when paging.total reports zero open incidents', async () => {
    (getListTestCaseIncidentStatus as jest.Mock).mockResolvedValueOnce({
      data: [],
      paging: { total: 0 },
    });

    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    const observabilityRow = result.current.rows[2];

    expect(observabilityRow.tone).toBe(AssetHealthTone.Success);
    expect(observabilityRow.badgeLabel).toBe(t('label.no-anomaly-plural'));
  });

  it('reads an asset without a contract as the create row, not an error', async () => {
    (getContractByEntityId as jest.Mock).mockRejectedValueOnce(
      new AxiosError('Not found', '404', undefined, undefined, {
        status: 404,
      } as AxiosError['response'])
    );

    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    expect(result.current.isError).toBe(false);
  });

  it('keeps the other rows when the user may not read the contract', async () => {
    (getContractByEntityId as jest.Mock).mockRejectedValueOnce(
      new AxiosError('Forbidden', '403', undefined, undefined, {
        status: 403,
      } as AxiosError['response'])
    );

    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    expect(result.current.isError).toBe(false);
    expect(result.current.rows).toHaveLength(4);
  });

  it('reports a contract that fails to load as an error, not as no contract', async () => {
    (getContractByEntityId as jest.Mock).mockRejectedValueOnce(
      new AxiosError('Server error', '500', undefined, undefined, {
        status: 500,
      } as AxiosError['response'])
    );

    const { result } = renderHook(() => useAssetHealth(TABLE), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));

    expect(result.current.isError).toBe(true);
  });
});
