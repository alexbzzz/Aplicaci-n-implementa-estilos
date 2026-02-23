import flet as ft

def main(page:ft.Page):
    page.title="Flet - estructuras"
    page.window.min_width=900
    page.window.min_height=600
    #prueba descomentando la siguiente línea:
    #page.window.maximized=True

    #Manejo de estilos
    estilo_texto1=ft.TextStyle(
        bgcolor="#61006a", #color de fondo
        color="#ffffff", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="monospace",
        size=30
    )

    estilo_texto2=ft.TextStyle(
        bgcolor="#000000", #color de fondo
        color="#A969A4", #color de texto
        weight=ft.FontWeight.W_600,
        font_family="baloo",
        size=16
    )

    estilo_texto3=ft.TextStyle(
        bgcolor="#6cdad5", #color de fondo
        color="#d82c06", #color de texto
        weight=ft.FontWeight.W_900,
        font_family="inter",
        size=54
    )

    #se crean los componentes
    #texto con aplicación de estilos
    texto1=ft.Text("Arriba", style=estilo_texto1)
    texto2=ft.Text("Medio", style=estilo_texto2) #crea otros estilos para texto2
    texto3=ft.Text("Abajo", style=estilo_texto3) #crea otros estilos para texto3
    page.add(texto1,texto2,texto3)

ft.app(target=main)