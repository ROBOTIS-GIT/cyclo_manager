// Copyright 2026 ROBOTIS CO., LTD.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.
//
// Author: Hyungyu Kim

// Relate device timestamps to the browser's monotonic clock without assuming
// that the robot and browser have synchronized wall clocks.
export type SnapshotClock = {
  sessionId: string;
  marker: number;
  remoteTime: number;
  receivedAt: number;
};

export function updateSnapshotClock(
  previous: SnapshotClock | null, sessionId: string, marker: number,
  remoteTime: number, receivedAt: number,
): SnapshotClock {
  if (previous?.sessionId === sessionId && previous.marker === marker) return previous;
  return { sessionId, marker, remoteTime, receivedAt };
}

export function snapshotTime(clock: SnapshotClock | null, now: number): number {
  return clock ? clock.remoteTime + Math.max(0, now - clock.receivedAt) : 0;
}
