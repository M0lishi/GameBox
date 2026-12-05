# GameBox

Сборник из восьми мини-игр. Установочные пакеты для 64-разрядных Windows и Ubuntu 24.04 доступны в артефактах успешного запуска **Actions → Build GameBox**.

## Установка

### Windows

Запустите `GameBox-1.0.0-Setup-x64.exe`. Установщик для текущего пользователя добавит GameBox в меню «Пуск». Удалить приложение можно через список установленных приложений Windows.

### Ubuntu 24.04

Откройте терминал в каталоге со скачанным пакетом и установите его.

```bash
sudo apt install ./gamebox_1.0.0_amd64.deb
```

GameBox появится в списке приложений. Его также можно запустить командой `gamebox`. Для удаления выполните `sudo apt remove gamebox`.

## Сборка установочных пакетов

Версия для обеих платформ хранится в [packaging/version.txt](packaging/version.txt). Команды выполняются из корня проекта. Готовые пакеты появятся в `dist/`.

### Windows

Потребуются Python 3.10 x64 и Inno Setup 6.7.

```powershell
py -3.10 -m venv build\venv-windows
.\build\venv-windows\Scripts\python.exe -m pip install -r requirements.txt pyinstaller
.\build\venv-windows\Scripts\python.exe -m PyInstaller GameBox.spec
& "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe" packaging\windows\GameBox.iss
```

### Ubuntu 24.04

```bash
sudo apt update
sudo apt install python3-venv libpython3.12 binutils libsdl2-2.0-0 libgl1 fontconfig fonts-dejavu-core
python3 -m venv build/venv-ubuntu
./build/venv-ubuntu/bin/python -m pip install -r requirements.txt pyinstaller
./build/venv-ubuntu/bin/python -m PyInstaller GameBox.spec
bash packaging/ubuntu/build-deb.sh
```
