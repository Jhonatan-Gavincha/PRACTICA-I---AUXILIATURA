package POLIMORFISMO.EJERCICIO1;
import java.util.Scanner;
public class Videojuego {
    private String nombre;
    private String plataforma;
    private int cantidadJugadores;
    public Videojuego(String nombre, String plataforma, int cantidadJugadores) {
        this.nombre = nombre;
        this.plataforma = plataforma;
        this.cantidadJugadores = cantidadJugadores;
    }
    public Videojuego(String nombre, String plataforma) {
        this(nombre, plataforma, 0); 
    }
    public Videojuego(String nombre) {
        this(nombre, "Desconocida", 0);
    }
    public String getNombre() {
        return nombre;
    }
    public void setNombre(String nombre) {
        this.nombre = nombre;
    }
    public String getPlataforma() {
        return plataforma;
    }
    public void setPlataforma(String plataforma) {
        this.plataforma = plataforma;
    }
    public int getCantidadJugadores() {
        return cantidadJugadores;
    }
    public void setCantidadJugadores(int cantidadJugadores) {
        this.cantidadJugadores = cantidadJugadores;
    }
    public void agregarJugadores() {
        cantidadJugadores += 1;
        System.out.println("Se agregó 1 jugador. Total: " + cantidadJugadores);
    }
    public void agregarJugadores(int cantidad) {
        if (cantidad > 0) {
            cantidadJugadores += cantidad;
            System.out.println("Se agregaron " + cantidad + " jugadores. Total: " + cantidadJugadores);
        } else {
            System.out.println("Cantidad inválida.");
        }
    }
    public void mostrarInfo() {
        System.out.println("Nombre: " + nombre);
        System.out.println("Plataforma: " + plataforma);
        System.out.println("Cantidad de jugadores: " + cantidadJugadores);
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Videojuego v1 = new Videojuego("FIFA 24", "PC", 5);
        Videojuego v2 = new Videojuego("Zelda: Breath of the Wild", "Nintendo Switch");
        System.out.println("=== Videojuego 1 ===");
        v1.mostrarInfo();
        System.out.println("\n=== Videojuego 2 ===");
        v2.mostrarInfo();
        System.out.println("\n--- Agregar un jugador a Videojuego 1 ---");
        v1.agregarJugadores();
        System.out.print("\nIngrese cantidad de jugadores a agregar a Videojuego 2: ");
        int cantidad = sc.nextInt();
        v2.agregarJugadores(cantidad);
        System.out.println("\n=== Información actualizada ===");
        v1.mostrarInfo();
        v2.mostrarInfo();
        sc.close();
    }
}

