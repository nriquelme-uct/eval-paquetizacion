from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.screen import MDScreen
import datetime, time

start_time = time.time()

def registrar_evento(evento):
  with open("eventos.log", "a") as f:
    timestamp = datetime.datetime.now()
    f.write(f"{timestamp} - {evento}\n")

def callback():
  end_time = time.time()
  final = end_time - start_time
  with open("eventos.log", "a") as f:
    timestamp = datetime.datetime.now()
    f.write(f"{timestamp} - Se ha cerrado la aplicacion luego de {round(final, 2)} segundos.\n")
  MDApp().stop()


class DemoApp(MDApp):

  def build(self):
    self.theme_cls.theme_style = "Dark"
    self.theme_cls.primary_palette = "Blue"
    return (
      MDScreen(
        MDRaisedButton(
          text="Registrar", 
          pos_hint={ "center_x": 0.5, "center_y": 0.55 }, 
          on_press= lambda x: registrar_evento("Boton registrar presionado")),
        MDRaisedButton(
          text="Cerrar y guardar tiempo",
          pos_hint={ "center_x": 0.5, "center_y": 0.45 },
          on_press= lambda x: callback())
          )
        )
 

DemoApp().run()