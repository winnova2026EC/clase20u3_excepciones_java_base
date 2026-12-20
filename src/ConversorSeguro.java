public class ConversorSeguro {

    public int parsearEnteroSeguro(String texto, int valorDefecto) {
        if (texto == null) {
            return valorDefecto;
        }
        try {
            return Integer.parseInt(texto.trim());
        } catch (NumberFormatException e) {
            System.out.println("[Error] Entero invalido: " + texto);
            return valorDefecto;
        }
    }
}
