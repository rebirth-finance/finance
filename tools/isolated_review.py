"""Start an offline review shell, never automatically fall back to the host."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from task import pin


def command(folder, image, args):
    packet = folder.resolve()
    if not (packet/'TASK.md').is_file() or ',' in str(packet):
        raise SystemExit('Bağımsız görev paketi gerekli')
    pin((packet/'TASK.md').read_text(encoding='utf8'))
    for path in packet.rglob('*'):
        if path.is_symlink() or path.name in ('.git','.env','.ssh') or not (path.is_file() or path.is_dir()):
            raise SystemExit('Paket uygun değil: '+str(path))
    if not re.fullmatch('sha256:[0-9a-f]{64}',image):
        raise SystemExit('Önceden hazırlanmış yerel imajın sabit kimliğini kullan.')
    return ['docker','run','--rm','--pull=never','--network=none','--read-only',
            '--cap-drop=ALL','--security-opt=no-new-privileges','--user=1000:1000',
            '--tmpfs=/tmp:rw,exec,nosuid,nodev,size=2g','--env=HOME=/tmp',
            '--mount','type=bind,src='+str(packet)+',dst=/input,readonly',
            '--entrypoint=/bin/sh','-it' if sys.stdin.isatty() else '-i',image,
            '-ec','cp -R /input /tmp/work; cd /tmp/work; chmod -R u+w .; exec "$@"',
            'review',*(args or ['/bin/sh'])]


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('packet',type=Path)
    parser.add_argument('image')
    parser.add_argument('args',nargs=argparse.REMAINDER)
    opts=parser.parse_args()
    cmd=command(opts.packet,opts.image,opts.args)
    if not shutil.which('docker'):
        raise SystemExit('Docker yok. Yalıtımsız çalıştırma yapılmadı.')
    sys.exit(subprocess.call(cmd))
