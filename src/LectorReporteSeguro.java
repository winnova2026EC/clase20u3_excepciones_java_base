public class LectorReporteSeguro {

    public String leerResumen(String nombreArchivo, boolean simularFallo) {
        try (RecursoReporte rep = new RecursoReporte(nombreArchivo)) {
            return rep.generarResumen(simularFallo);
        } catch (IllegalStateException e) {
            return "Recuperado de fallo: " + e.getMessage();
        }
    }
}
