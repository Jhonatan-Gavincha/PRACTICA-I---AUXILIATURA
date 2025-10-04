package POLIMORFISMO.EJERCICIO4;
public class Parada {
    private String[] admins;
    private String[][] autos;
    private String nombreP;
    private int nroAdmins;
    private int nroAutos;
    public Parada() {
        this.nombreP = "Sin nombre";
        this.admins = new String[10];
        this.autos = new String[10][3]; 
        this.nroAdmins = 0;
        this.nroAutos = 0;
    }
    public Parada(String nombreP) {
        this.nombreP = nombreP;
        this.admins = new String[10];
        this.autos = new String[10][3];
        this.nroAdmins = 0;
        this.nroAutos = 0;
    }
    public void mostrar() {
        System.out.println("\n=== PARADA: " + this.nombreP + " ===");
        System.out.println("Administradores:");
        for (int i = 0; i < nroAdmins; i++) {
            System.out.println("  " + (i+1) + ". " + admins[i]);
        }
        System.out.println("Autos:");
        for (int i = 0; i < nroAutos; i++) {
            System.out.println("  " + (i+1) + ". Modelo: " + autos[i][0] + 
                             ", Conductor: " + autos[i][1] + 
                             ", Placa: " + autos[i][2]);
        }
    }
    public void adicionar(String admin) {
        if (nroAdmins < 10) {
            admins[nroAdmins] = admin;
            nroAdmins++;
            System.out.println("Administrador '" + admin + "' agregado");
        } else {
            System.out.println("No se pueden agregar más administradores");
        }
    }
    public void adicionar(String modelo, String conductor, String placa) {
        if (nroAutos < 10) {
            autos[nroAutos][0] = modelo;
            autos[nroAutos][1] = conductor;
            autos[nroAutos][2] = placa;
            nroAutos++;
            System.out.println("Auto '" + modelo + "' agregado");
        } else {
            System.out.println("No se pueden agregar más autos");
        }
    }
    public static void main(String[] args) {
        System.out.println("=== PRUEBA ===");
        Parada parada1 = new Parada("Parada Central");
        parada1.adicionar("Juan Pérez");
        parada1.adicionar("María García");
        parada1.adicionar("Carlos López");
        parada1.adicionar("Toyota Corolla", "Pedro Ramirez", "ABC-123");
        parada1.adicionar("Honda Civic", "Ana Torres", "XYZ-789");
        parada1.adicionar("Nissan Sentra", "Luis Mendoza", "DEF-456");
        parada1.mostrar();
        System.out.println("\n=== PARADA POR DEFECTO ===");
        Parada parada2 = new Parada();
        parada2.mostrar();
    }
}