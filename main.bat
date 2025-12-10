@echo off
setlocal enabledelayedexpansion

echo.
echo Verificando instalacao do Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python não encontrado!
    echo Baixe e instale o Python em: https://www.python.org/downloads/
    pause
    exit /b
)

echo.
echo Criando (ou ativando) ambiente virtual...
if not exist venv (
    echo Criando ambiente virtual...
    python -m venv venv
)
call venv\Scripts\activate

echo.
echo Verificando dependencias...

rem Flag para saber se precisamos instalar algo
set NEED_INSTALL=0

rem Lista de dependencias
for %%P in (pandas datasets tqdm matplotlib) do (
    python -c "import %%P" >nul 2>&1
    if errorlevel 1 (
        echo Pacote '%%P' nao encontrado.
        set NEED_INSTALL=1
    )
)

if %NEED_INSTALL%==1 (
    echo.
    echo Instalando dependencias do requirements.txt...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo Todas as dependencias ja estao instaladas.
)

echo.
echo Iniciando o programa...
python main.py

echo.
pause
@echo off
setlocal enabledelayedexpansion

echo.
echo Verificando instalacao do Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python não encontrado!
    echo Baixe e instale o Python em: https://www.python.org/downloads/
    pause
    exit /b
)

echo.
echo Criando (ou ativando) ambiente virtual...
if not exist venv (
    echo Criando ambiente virtual...
    python -m venv venv
)
call venv\Scripts\activate

echo.
echo Verificando dependencias...

rem Flag para saber se precisamos instalar algo
set NEED_INSTALL=0

rem Lista de dependencias
for %%P in (pandas datasets tqdm matplotlib) do (
    python -c "import %%P" >nul 2>&1
    if errorlevel 1 (
        echo Pacote '%%P' nao encontrado.
        set NEED_INSTALL=1
    )
)

if %NEED_INSTALL%==1 (
    echo.
    echo Instalando dependencias do requirements.txt...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo Todas as dependencias ja estao instaladas.
)

echo.
echo Iniciando o programa...
python main.py

echo.
pause
@echo off
setlocal enabledelayedexpansion

echo.
echo Verificando instalacao do Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python não encontrado!
    echo Baixe e instale o Python em: https://www.python.org/downloads/
    pause
    exit /b
)

echo.
echo Criando (ou ativando) ambiente virtual...
if not exist venv (
    echo Criando ambiente virtual...
    python -m venv venv
)
call venv\Scripts\activate

echo.
echo Verificando dependencias...

rem Flag para saber se precisamos instalar algo
set NEED_INSTALL=0

rem Lista de dependencias
for %%P in (pandas datasets tqdm matplotlib) do (
    python -c "import %%P" >nul 2>&1
    if errorlevel 1 (
        echo Pacote '%%P' nao encontrado.
        set NEED_INSTALL=1
    )
)

if %NEED_INSTALL%==1 (
    echo.
    echo Instalando dependencias do requirements.txt...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo Todas as dependencias ja estao instaladas.
)

echo.
echo Iniciando o programa...
python main.py

echo.
pause
@echo off
setlocal enabledelayedexpansion

echo.
echo Verificando instalacao do Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python não encontrado!
    echo Baixe e instale o Python em: https://www.python.org/downloads/
    pause
    exit /b
)

echo.
echo Criando (ou ativando) ambiente virtual...
if not exist venv (
    echo Criando ambiente virtual...
    python -m venv venv
)
call venv\Scripts\activate

echo.
echo Verificando dependencias...

rem Flag para saber se precisamos instalar algo
set NEED_INSTALL=0

rem Lista de dependencias
for %%P in (pandas datasets tqdm matplotlib) do (
    python -c "import %%P" >nul 2>&1
    if errorlevel 1 (
        echo Pacote '%%P' nao encontrado.
        set NEED_INSTALL=1
    )
)

if %NEED_INSTALL%==1 (
    echo.
    echo Instalando dependencias do requirements.txt...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo Todas as dependencias ja estao instaladas.
)

echo.
echo Iniciando o programa...
python main.py

echo.
pause
