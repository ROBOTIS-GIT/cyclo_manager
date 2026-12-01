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

"""Select a diagnostic worker without loading the other worker's dependencies."""

import argparse


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog='python3 -m cyclo_manager.diagnostics',
        description='Run robot hardware or camera diagnostics without bringup.',
    )
    checks = parser.add_subparsers(dest='check', required=True)
    checks.add_parser('robot', add_help=False, help='Check DYNAMIXEL devices and boards')
    checks.add_parser('camera', add_help=False, help='Check RealSense and ZED streams')
    args, remaining = parser.parse_known_args(argv)
    if args.check == 'robot':
        from .robot.__main__ import main as run
    else:
        from .camera.__main__ import main as run
    return run(remaining, prog=f'{parser.prog} {args.check}')


if __name__ == '__main__':
    raise SystemExit(main())
