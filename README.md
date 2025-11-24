# Evaluación de paquetización

## Explicación del proyecto
El proyecto presente en el repositorio es una simple aplicación hecha con Kivy para testear el proceso de paquetización mediante Buildozer a través de WSL2.
Se siguió el proceso estándar de creación de Kivy
```
>> wsl --install ubuntu
$ sudo apt update
$ sudo apt install -y python3 python3-pip python3-venv build-essential git zip unzip openjdk-17-jdk
$ python3 -m venv kivy_wsl_env
$ source kivy_wsl_env/bin/activate
$ pip install --upgrade pip setuptools wheel
$ pip install buildozer cython==0.29.37     # Especificamos la versión de Cython para evitar errores
$ buildozer --version     # Para verificar la correcta instalación y versión de buildozer
$ cd mnt/c/Users/<Usuario>/<path aplicación>
$ buildozer init
$ buildozer -v android debug
```

## Dependencias
- Kivy 2.1.3
- KivyMD 1.2.0

## Instalación
Para instalar el APK es necesario autorizar el permiso a aplicaciones desconocidas del emulador o dispositivo móvil.
En el caso del entorno virtual es necesario seguir los pasos estándar para la instalación de Kivy
- python -m pip install virtualenv setuptools
- python -m venv kivy_venv
- path/directorio/Scripts/activate
- python -m pip install "kivy[base]" kivymd

## Ejecución
Para ejecutar la aplicación paquetizada simplemente hace falta ejecutar el proyecto mediante un emulador o un dispositivo móvil.  
Para ejecutar la aplicación dentro del repositorio es necesario crear el entorno virtual mediante los comandos python para instalar las dependencias.



## Métricas implementadas
- Numero de veces que se oprime un botón marcado
- Tiempo de actividad de aplicación marcada por botón dedicado


