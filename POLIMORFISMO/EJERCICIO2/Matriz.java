package POLIMORFISMO.EJERCICIO2;
public class Matriz {
    private float[][] matriz;  
    private final int FILAS = 10;
    private final int COLUMNAS = 10;
    public Matriz() {
        matriz = new float[FILAS][COLUMNAS];
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                if (i == j) {
                    matriz[i][j] = 1.0f;
                } else {
                    matriz[i][j] = 0.0f;
                }
            }
        }
    }
    public Matriz(float[][] valores) {
        matriz = new float[FILAS][COLUMNAS];
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                matriz[i][j] = valores[i][j];
            }
        }
    }
    public Matriz sumar(Matriz otra) {
        float[][] resultado = new float[FILAS][COLUMNAS];
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                resultado[i][j] = this.matriz[i][j] + otra.matriz[i][j];
            }
        }
        return new Matriz(resultado);
    }
    public Matriz restar(Matriz otra) {
        float[][] resultado = new float[FILAS][COLUMNAS];
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                resultado[i][j] = this.matriz[i][j] - otra.matriz[i][j];
            }
        }
        return new Matriz(resultado);
    }
    public boolean igual(Matriz otra) {
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                if (this.matriz[i][j] != otra.matriz[i][j]) {
                    return false;
                }
            }
        }
        return true;
    }
    public void mostrar() {
        for (int i = 0; i < FILAS; i++) {
            for (int j = 0; j < COLUMNAS; j++) {
                System.out.print(matriz[i][j] + "\t");
            }
            System.out.println();
        }
    }
    public static void main(String[] args) {
        Matriz m1 = new Matriz();
        System.out.println("=== Matriz Identidad ===");
        m1.mostrar();
        float[][] valores = new float[10][10];
        for (int i = 0; i < 10; i++)
            for (int j = 0; j < 10; j++)
                valores[i][j] = i + j;
        Matriz m2 = new Matriz(valores);
        System.out.println("\n=== Matriz m2 ===");
        m2.mostrar();
        Matriz suma = m1.sumar(m2);
        System.out.println("\n=== Suma m1 + m2 ===");
        suma.mostrar();
        Matriz resta = m2.restar(m1);
        System.out.println("\n=== Resta m2 - m1 ===");
        resta.mostrar();
        System.out.println("\n¿m1 es igual a m2? " + m1.igual(m2));
    }
}

