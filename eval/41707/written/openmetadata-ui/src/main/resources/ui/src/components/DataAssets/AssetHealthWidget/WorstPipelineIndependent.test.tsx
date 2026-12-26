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
import { ReactNode } from 'react';
import { Table } from '../../../generated/entity/data/table';
import { PipelineState } from '../../../generated/entity/services/ingestionPipelines/ingestionPipeline';
import APIClient from '../../../rest/axiosClient';
import {
  AssetHealthCategory,
  AssetHealthCTAType,
  AssetHealthTone,
} from './AssetHealthWidget.interface';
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
  default: {
    get: jest.fn(),
    interceptors: {
      request: { use: jest.fn(), eject: jest.fn() },
      response: { use: jest.fn(), eject: jest.fn() },
    },
  },
}));
jest.mock('../../../rest/testAPI', () => ({
  getTestCaseExecutionSummary: jest.fn().mockResolvedValue({}),
}));

const TABLE = {
  id: 'table-id',
  name: 'orders',
  fullyQualifiedName: 'shop.db.sch.orders',
  service: { id: 's', type: 'databaseService', fullyQualifiedName: 'shop' },
} as Table;

/** The pipelines of the service in name order, each with the state of its last run. */
const pipelineRow = async (...states: (PipelineState | undefined)[]) => {
  const pipelines = states.map((pipelineState, i) => ({
    id: `p${i}`,
    name: `metadata_${i}`,
    fullyQualifiedName: `shop.metadata_${i}`,
    pipelineStatuses: pipelineState
      ? [{ runId: `r${i}`, startDate: 1000 - i, pipelineState }]
      : [],
  }));
  // The server returns no more than it is asked for.
  (APIClient.get as jest.Mock).mockImplementation(
    async (
      url: string,
      { params = {} }: { params?: { limit?: number; after?: string } } = {}
    ) => {
      expect(url).toBe('/services/ingestionPipelines');

      const { limit = 10, after } = params;
      const from = Number(after ?? 0);
      const to = from + limit;

      return {
        data: {
          data: pipelines.slice(from, to),
          paging: {
            total: pipelines.length,
            ...(to < pipelines.length ? { after: String(to) } : {}),
          },
        },
      };
    }
  );
  const client = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });
  const { result } = renderHook(() => useAssetHealth(TABLE), {
    wrapper: ({ children }: { children: ReactNode }) => (
      <QueryClientProvider client={client}>{children}</QueryClientProvider>
    ),
  });
  await waitFor(() => expect(result.current.isLoading).toBe(false));
  const row = result.current.rows.find(
    ({ category }) => category === AssetHealthCategory.Pipeline
  );

  return { tone: row?.tone, cta: row?.cta?.type };
};

const { Success, Failed, PartialSuccess, Running } = PipelineState;

describe('pipeline health of a service with several metadata pipelines', () => {
  it.each([
    ['the second', [Success, Failed]],
    ['the first', [Failed, Success]],
    ['the last of many', [Success, Success, Success, Success, Failed]],
    ['one after a partial success', [PartialSuccess, Failed]],
    ['one after a pipeline that never ran', [undefined, Failed]],
  ])('shows the failure of %s', async (_name, states) => {
    expect(await pipelineRow(...states)).toEqual({
      tone: AssetHealthTone.Error,
      cta: undefined,
    });
  });

  it('shows a partial success rather than a success', async () => {
    expect((await pipelineRow(Success, PartialSuccess)).tone).toBe(
      AssetHealthTone.Warning
    );
  });

  it('shows the result of the only pipeline that ran', async () => {
    expect(await pipelineRow(undefined, Success)).toEqual({
      tone: AssetHealthTone.Success,
      cta: undefined,
    });
  });

  it('shows success when every pipeline succeeded', async () => {
    expect((await pipelineRow(Success, Success)).tone).toBe(
      AssetHealthTone.Success
    );
  });

  it.each([
    [Success, AssetHealthTone.Success],
    [Failed, AssetHealthTone.Error],
    [Running, AssetHealthTone.Info],
  ])('shows the state of a single pipeline: %s', async (state, tone) => {
    expect(await pipelineRow(state)).toEqual({ tone, cta: undefined });
  });

  it('asks to link a pipeline when there is none', async () => {
    expect((await pipelineRow()).cta).toBe(AssetHealthCTAType.LinkPipeline);
  });
});
