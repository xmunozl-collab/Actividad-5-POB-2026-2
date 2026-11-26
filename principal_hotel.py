from hotel import Hotel
from ventana_principal_hotel import VentanaPrincipalHotel


class Principal:
    def main():
        hotel = Hotel()
        ventana = VentanaPrincipalHotel(hotel)
        ventana.mainloop()


if __name__ == "__main__":
    Principal.main()
