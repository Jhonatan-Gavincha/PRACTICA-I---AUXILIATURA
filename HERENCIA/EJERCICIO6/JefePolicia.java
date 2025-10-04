package HERENCIA.EJERCICIO6;
interface Persona {
    String getNombre();
    String getApellido();
}
interface Empleado {
    double getSueldo();
}
interface Policia {
    String getGrado();
}
public class JefePolicia implements Persona, Empleado, Policia {
    private String nombre;
    private String apellido;
    private double sueldo;
    private String grado;
    public JefePolicia(String nombre, String apellido, double sueldo, String grado) {
        this.nombre = nombre;
        this.apellido = apellido;
        this.sueldo = sueldo;
        this.grado = grado;
    }
    public String getNombre() {
        return nombre;
    }
    public String getApellido() {
        return apellido;
    }
    public double getSueldo() {
        return sueldo;
    }
    public String getGrado() {
        return grado;
    }
    public void mostrarDatos() {
        System.out.println("Nombre: " + nombre + " " + apellido);
        System.out.println("Sueldo: $" + sueldo);
        System.out.println("Grado: " + grado);
        System.out.println("--------------------------");
    }
    public static void main(String[] args) {
        JefePolicia jefe1 = new JefePolicia("Carlos", "Gomez", 5000.0, "Teniente");
        JefePolicia jefe2 = new JefePolicia("Luis", "Martinez", 6000.0, "Capitán");
        System.out.println("=== Datos de los jefes de policía ===");
        jefe1.mostrarDatos();
        jefe2.mostrarDatos();
        if (jefe1.getSueldo() > jefe2.getSueldo()) {
            System.out.println("Mayor sueldo: " + jefe1.getNombre() + " " + jefe1.getApellido());
        } else {
            System.out.println("Mayor sueldo: " + jefe2.getNombre() + " " + jefe2.getApellido());
        }
        if (jefe1.getGrado().equals(jefe2.getGrado())) {
            System.out.println("Ambos tienen el mismo grado: " + jefe1.getGrado());
        } else {
            System.out.println("No tienen el mismo grado.");
        }
    }
}

