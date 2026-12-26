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

import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
} from '@testing-library/react';
import { SOCKET_EVENTS } from '../../../../../../constants/constants';
import { importTeam, importUserInTeam } from '../../../../../../rest/teamsAPI';
import { showErrorToast } from '../../../../../../utils/ToastUtils';

jest.mock('react-i18next', () => ({
  useTranslation: () => ({
    t: (key: string, params?: Record<string, unknown>) =>
      params ? `${key}${JSON.stringify(params)}` : key,
  }),
}));

// Controllable socket so tests can capture the registered handler and emit
// payloads, and assert cleanup removes only this component's listener.
const mockSocket = { on: jest.fn(), off: jest.fn() };

jest.mock(
  '../../../../../../context/WebSocketProvider/WebSocketProvider',
  () => ({ useWebSocketConnector: () => ({ socket: mockSocket }) })
);

jest.mock('../../../../../../rest/teamsAPI', () => ({
  importTeam: jest.fn().mockResolvedValue({ jobId: 'job-1' }),
  importUserInTeam: jest.fn().mockResolvedValue({ jobId: 'job-1' }),
}));

jest.mock('../../../../../../utils/ToastUtils', () => ({
  showErrorToast: jest.fn(),
}));

jest.mock('./MembersImportResultTable', () => () => (
  <div data-testid="import-result-table" />
));

import MembersImportForm from './MembersImportForm';

const emitCsvImportChannel = async (payload: Record<string, unknown>) => {
  const call = mockSocket.on.mock.calls.find(
    ([channel]) => channel === SOCKET_EVENTS.CSV_IMPORT_CHANNEL
  );
  // The handler fetches the result on completion (async), so flush microtasks.
  await act(async () => {
    call?.[1](JSON.stringify(payload));
  });
};


const RESULT = {
  status: 'success',
  numberOfRowsPassed: 1,
  numberOfRowsProcessed: 1,
  numberOfRowsFailed: 0,
};

/** Starts a preview whose request is still open while the given messages arrive. */
const previewWith = async (
  messages: Record<string, unknown>[],
  importType: 'teams' | 'users' = 'teams'
) => {
  let answer: (value: { jobId: string }) => void = () => undefined;
  const request = importType === 'teams' ? importTeam : importUserInTeam;
  (request as jest.Mock).mockReturnValueOnce(
    new Promise((resolve) => {
      answer = resolve;
    })
  );
  render(
    <MembersImportForm fqn="Org" importType={importType} onClose={jest.fn()} />
  );
  await act(async () => {
    fireEvent.change(screen.getByTestId('members-import-input'), {
      target: {
        files: [new File(['name\nfoo'], 'members.csv', { type: 'text/csv' })],
      },
    });
  });
  await waitFor(() => expect(screen.getByTestId('next-preview')).toBeEnabled());
  await act(async () => {
    fireEvent.click(screen.getByTestId('next-preview'));
  });
  for (const message of messages) {
    await emitCsvImportChannel(message);
  }
  await act(async () => {
    answer({ jobId: 'mine' });
  });
};

const isWaiting = () => screen.queryByTestId('import-processing') !== null;
const hasPreview = () => screen.queryByTestId('import-result-table') !== null;

describe('messages of other imports while an import is starting', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it.each(['teams', 'users'] as const)(
    'shows the preview of this import of %s after a message of another one',
    async (importType) => {
      await previewWith(
        [
          { jobId: 'mine', status: 'COMPLETED', result: RESULT },
          { jobId: 'other', status: 'IN_PROGRESS' },
        ],
        importType
      );

      await waitFor(() => expect(hasPreview()).toBe(true));

      expect(isWaiting()).toBe(false);
    }
  );

  it('shows the preview among messages of several imports', async () => {
    await previewWith([
      { jobId: 'a', status: 'STARTED' },
      { jobId: 'mine', status: 'COMPLETED', result: RESULT },
      { jobId: 'b', status: 'FAILED', error: 'not mine' },
      { jobId: 'a', status: 'COMPLETED', result: RESULT },
    ]);

    await waitFor(() => expect(hasPreview()).toBe(true));

    expect(isWaiting()).toBe(false);
    expect(showErrorToast).not.toHaveBeenCalled();
  });

  it('shows the failure of this import after a message of another one', async () => {
    await previewWith([
      { jobId: 'mine', status: 'FAILED', error: 'bad header' },
      { jobId: 'other', status: 'IN_PROGRESS' },
    ]);

    await waitFor(() => expect(isWaiting()).toBe(false));

    expect(showErrorToast).toHaveBeenCalledWith('bad header');
  });

  it('does not take the result of another import for its own', async () => {
    await previewWith([
      { jobId: 'other', status: 'COMPLETED', result: RESULT },
    ]);

    expect(hasPreview()).toBe(false);
    expect(isWaiting()).toBe(true);
  });

  it('still shows a result that arrives after the import started', async () => {
    await previewWith([{ jobId: 'other', status: 'IN_PROGRESS' }]);
    await emitCsvImportChannel({
      jobId: 'mine',
      status: 'COMPLETED',
      result: RESULT,
    });

    await waitFor(() => expect(hasPreview()).toBe(true));
  });
});
