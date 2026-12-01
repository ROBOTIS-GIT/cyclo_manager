# Copyright 2026 ROBOTIS CO., LTD.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# Author: Hyungyu Kim

"""Latest-frame exchange between the camera worker and its supervising Agent."""

import hashlib
import os
from pathlib import Path
import time

LEASE_SECONDS = 3


def frame_paths(directory, camera_id, view='color'):
    identity = camera_id if view == 'color' else f'{camera_id}\0{view}'
    key = hashlib.sha256(identity.encode()).hexdigest()
    root = Path(directory)
    return root / f'{key}.jpg', root / f'{key}.requested'


def requested(path):
    try:
        return time.time() - path.stat().st_mtime < LEASE_SECONDS
    except FileNotFoundError:
        return False


def publish(path, data):
    temporary = path.with_suffix('.tmp')
    temporary.write_bytes(data)
    os.replace(temporary, path)


def read_latest(path):
    try:
        with path.open('rb') as stream:
            stat = os.fstat(stream.fileno())
            if time.time() - stat.st_mtime > LEASE_SECONDS:
                return None
            return stat.st_mtime_ns, stream.read()
    except FileNotFoundError:
        return None
