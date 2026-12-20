public class ValidadorEdad {

    public String validar(int edad) {
        if (edad < 1 || edad > 120) {
            throw new IllegalArgumentException("Edad fuera de rango: " + edad);
        }
        return "Edad valida: " + edad;
    }
}
