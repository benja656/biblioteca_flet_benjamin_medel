import flet as ft 

import requests

API_URL = "http://127.0.0.1:8000/libros/"   

def main(page: ft.page):


    page.title = "biblioteca escolar"
    page.padding = 30
    page.theme_mode = ft.thememode.LIGTH
    