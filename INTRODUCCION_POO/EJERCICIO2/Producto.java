package INTRODUCCION_POO.EJERCICIO2;
public class Producto {
    private String nombre;
    private double precio;
    private int stock;
    public Producto(String nombre, double precio, int stock) {
        this.nombre = nombre;
        this.precio = precio;
        this.stock = stock;
    }
    public void vender(int cantidad) {
        if (cantidad <= 0) {
            System.out.println("La cantidad debe ser mayor a cero.");
        } else if (cantidad > stock) {
            System.out.println("No hay suficiente stock para vender " + cantidad + " unidades.");
        } else {
            stock -= cantidad;
            double total = cantidad * precio;
            System.out.println("Venta realizada. Total: Bs. " + total);
        }
    }
    public void reabastecer(int cantidad) {
        if (cantidad > 0) {
            stock += cantidad;
            System.out.println("Stock incrementado en " + cantidad + " unidades.");
        } else {
            System.out.println("La cantidad debe ser mayor a cero.");
        }
    }
    public void mostrarInfo() {
        System.out.println("Producto: " + nombre);
        System.out.println("Precio: Bs. " + precio);
        System.out.println("Stock disponible: " + stock);
    }
    public static void main(String[] args) {
        Producto p1 = new Producto("Gaseosa", 8.50, 20);
        p1.mostrarInfo();
        p1.vender(5);
        p1.reabastecer(10);
        p1.mostrarInfo();
    }
}
