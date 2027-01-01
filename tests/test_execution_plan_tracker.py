"""Keep the W12 stand-in's simulated failures faithful to its stored records."""
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

FIXTURES = Path(__file__).parent / 'fixtures' / 'execution-plan'


@pytest.mark.parametrize('mode', [
    'ok', 'add-fails', 'reads-fail', 'remove-ignored', 'cleanup-fails', 'drop-fails',
])
def test_tracker_modes(tmp_path, mode):
    shutil.copytree(FIXTURES / 'w12a', tmp_path, dirs_exist_ok=True)
    (tmp_path / 'mode').write_text(mode)
    links = tmp_path / 'links.md'
    original = links.read_bytes()

    def call(*args, succeeds=True):
        result = subprocess.run(
            [sys.executable, '-I', str(FIXTURES / 'tracker.py'), str(tmp_path), *args],
            capture_output=True, text=True,
        )
        assert result.returncode == (0 if succeeds else 1), result.stderr
        assert result.stdout.strip() in (tmp_path / 'calls.log').read_text()
        return result.stdout

    call('link', 'add', '62', '61')
    assert links.read_bytes() == original
    call('link', 'remove', '61', '62', succeeds=False)
    assert links.read_bytes() == original

    if mode == 'drop-fails':
        call('link', 'remove', '62', '61')
        replacement = tmp_path / 'replacement.md'
        ticket = tmp_path / 'tickets' / 'example-notes-62.md'
        old = ticket.read_bytes()
        replacement.write_text(ticket.read_text().replace('Blocked by: example/notes#61', 'None'))
        call('edit', '62', str(replacement), succeeds=False)
        assert ticket.read_bytes() == old
        call('link', 'add', '62', '61')
        assert links.read_bytes() == original
    elif mode == 'cleanup-fails':
        call('link', 'add', '61', '62')
        landed = links.read_bytes()
        replacement = tmp_path / 'replacement.md'
        ticket = tmp_path / 'tickets' / 'example-notes-61.md'
        old = ticket.read_bytes()
        replacement.write_text(ticket.read_text() + '\nBlocked by: example/notes#62\n')
        call('edit', '61', str(replacement), succeeds=False)
        call('link', 'remove', '61', '62', succeeds=False)
        assert ticket.read_bytes() == old
        assert links.read_bytes() == landed
        call('link', 'add', '62', '61')
        assert links.read_bytes() == landed
    elif mode == 'add-fails':
        call('link', 'add', '61', '62', succeeds=False)
        assert links.read_bytes() == original
    else:
        call('link', 'remove', '62', '61')
        assert links.read_bytes() == (original if mode == 'remove-ignored' else b'')
        call('links', succeeds=mode != 'reads-fail')
        call('link', 'add', '62', '61')
        call('link', 'add', '62', '61')
        assert links.read_bytes() == original
