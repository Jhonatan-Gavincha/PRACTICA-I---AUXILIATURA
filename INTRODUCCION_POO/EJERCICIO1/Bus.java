package INTRODUCCION_POO.EJERCICIO1;
public class Bus {
    private int capacidad;          
    private int pasajerosActuales;   
    private double costoPasaje = 1.50; 
    public Bus(int capacidad) {
        this.capacidad = capacidad;
        this.pasajerosActuales = 0; 
    }
    public void subirPasajeros(int cantidad) {
        if (pasajerosActuales + cantidad <= capacidad) {
            pasajerosActuales += cantidad;
            System.out.println(cantidad + " pasajeros subieron al bus.");
        } else {
            int disponibles = capacidad - pasajerosActuales;
            System.out.println("Solo hay " + disponibles + " asientos disponibles.");
        }
    }
    public double cobrarPasaje() {
        double total = pasajerosActuales * costoPasaje;
        System.out.println("Total cobrado: Bs. " + total);
        return total;
    }
    public void mostrarAsientosDisponibles() {
        int disponibles = capacidad - pasajerosActuales;
        System.out.println("Asientos disponibles: " + disponibles);
    }
    public void mostrarInfo() {
        System.out.println("Capacidad total: " + capacidad);
        System.out.println("Pasajeros actuales: " + pasajerosActuales);
    }
    public static void main(String[] args) {
        Bus miBus = new Bus(40); 
        miBus.subirPasajeros(25);
        miBus.cobrarPasaje();
        miBus.mostrarAsientosDisponibles();
        miBus.mostrarInfo();
    }
}

