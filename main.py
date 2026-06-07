from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)



print("1. Documental General")
print("2. Mente Elite")

opcion = input("\nSelecciona una opción: ")

tema = input("Tema del video: ")

canales = {
    "1": "documental_general",
    "2": "mente_elite"
}

canal = canales.get(opcion, "documental_general")

if canal == "mente_elite":
    print("\nCanal seleccionado: Mente Elite")
    duracion = 35
    palabras_objetivo = 4500
else:
    print("\nCanal seleccionado: Documental General")
    duracion = int(input("Duración en minutos: "))
    palabras_objetivo = duracion * 150


ruta_template = f"templates/canales/{canal}.txt"
print(f"Template seleccionado: {ruta_template}")
with open(ruta_template, "r", encoding="utf-8") as archivo:
    prompt = archivo.read()

prompt = prompt.format(
    tema=tema,
    duracion=duracion,
    palabras_objetivo=palabras_objetivo
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)


nombre_archivo = tema.lower().replace(" ", "_") + ".md"

ruta = f"outputs/{nombre_archivo}"

with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write(response.text)

print(f"Guion guardado en: {ruta}")