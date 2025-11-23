class Problema {
  final int id;
  final String titulo;
  final String enunciado;
  final String metodo;
  final String funcion;
  final Map<String, dynamic> parametros;
  final String resolucion;
  final bool tieneGrafico;

  Problema({
    required this.id,
    required this.titulo,
    required this.enunciado,
    required this.metodo,
    required this.funcion,
    required this.parametros,
    required this.resolucion,
    this.tieneGrafico = false,
  });
}
