"""OS variables required by the isolated interpreter, without application secrets."""
import os
from pathlib import Path


def model_environment(executable):
    names = ('SystemRoot', 'WINDIR', 'SystemDrive', 'TEMP', 'TMP', 'USERPROFILE',
             'LOCALAPPDATA', 'APPDATA', 'COMSPEC', 'NUMBER_OF_PROCESSORS', 'PROCESSOR_ARCHITECTURE')
    env = {key: os.environ[key] for key in names if key in os.environ}
    paths = [str(Path(executable).parent)]
    if os.environ.get('SystemRoot'):
        paths.append(str(Path(os.environ['SystemRoot']) / 'System32'))
    else:
        paths.extend(os.defpath.split(os.pathsep))
    env.update(PATH=os.pathsep.join(paths), PYTHONHASHSEED='0', OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    return env
