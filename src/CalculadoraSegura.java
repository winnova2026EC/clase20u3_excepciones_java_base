import java.util.Locale;

public class CalculadoraSegura {

    public String dividirConRegistro(int a, int b) {
        try {
            if (b == 0) {
                throw new ArithmeticException("Division por cero");
            }
            return "Resultado: " + String.format(Locale.US, "%.2f", (double) a / b);
        } catch (ArithmeticException e) {
            return "Error matematico: " + e.getMessage();
        } finally {
            System.out.println("  [Finally] Operacion " + a + " / " + b + " finalizada");
        }
    }
}
