import 'package:flutter/material.dart';
import 'package:fl_chart/fl_chart.dart';
import 'dart:math' as math;

class GraficoWidget extends StatefulWidget {
  final int problemaId;

  const GraficoWidget({Key? key, required this.problemaId}) : super(key: key);

  @override
  State<GraficoWidget> createState() => _GraficoWidgetState();
}

class _GraficoWidgetState extends State<GraficoWidget>
    with SingleTickerProviderStateMixin {
  late AnimationController _controller;
  late Animation<double> _animation;
  int _currentIteration = 0;
  bool _isPlaying = false;

  @override
  void initState() {
    super.initState();
    _controller = AnimationController(
      duration: const Duration(milliseconds: 500),
      vsync: this,
    );
    _animation = Tween<double>(begin: 0, end: 1).animate(_controller);
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _nextIteration(int maxIterations) {
    if (_currentIteration < maxIterations) {
      setState(() {
        _currentIteration++;
      });
      _controller.forward(from: 0);
    }
  }

  void _previousIteration() {
    if (_currentIteration > 0) {
      setState(() {
        _currentIteration--;
      });
    }
  }

  void _reset() {
    setState(() {
      _currentIteration = 0;
    });
  }

  void _playAnimation(int maxIterations) async {
    setState(() {
      _isPlaying = true;
      _currentIteration = 0;
    });

    for (int i = 0; i <= maxIterations; i++) {
      if (!_isPlaying) break;
      setState(() {
        _currentIteration = i;
      });
      await _controller.forward(from: 0);
      await Future.delayed(const Duration(milliseconds: 800));
    }

    setState(() {
      _isPlaying = false;
    });
  }

  void _stopAnimation() {
    setState(() {
      _isPlaying = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.1),
            blurRadius: 8,
            offset: const Offset(0, 2),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              const Icon(Icons.show_chart, color: Color(0xFF4CAF50)),
              const SizedBox(width: 8),
              const Text(
                'GRÁFICO INTERACTIVO',
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF333333),
                ),
              ),
              const Spacer(),
              Text(
                'Iteración: $_currentIteration',
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF4CAF50),
                ),
              ),
            ],
          ),
          const SizedBox(height: 16),
          SizedBox(
            height: 300,
            child: AnimatedBuilder(
              animation: _animation,
              builder: (context, child) {
                return _buildGrafico();
              },
            ),
          ),
          const SizedBox(height: 12),
          _buildLeyenda(),
          const SizedBox(height: 12),
          _buildControles(),
        ],
      ),
    );
  }

  Widget _buildGrafico() {
    switch (widget.problemaId) {
      case 1:
        return _graficoProblema1();
      case 2:
        return _graficoProblema2();
      case 3:
        return _graficoProblema3();
      case 4:
        return _graficoProblema4();
      case 5:
        return _graficoProblema5();
      default:
        return const Center(child: Text('Sin gráfico'));
    }
  }

  Widget _buildLeyenda() {
    List<Widget> items = [];

    switch (widget.problemaId) {
      case 1:
        items = [
          _legendItem(const Color(0xFF4CAF50), 'f(x) = √x·cos(x)'),
          _legendItem(const Color(0xFFFF9800), 'Puntos de derivadas'),
        ];
        break;
      case 2:
        items = [
          _legendItem(const Color(0xFF2196F3), 'Curva original'),
          _legendItem(const Color(0xFFFF9800), 'Trapecios (n=12)'),
        ];
        break;
      case 3:
        items = [
          _legendItem(const Color(0xFF9C27B0), 'f(x) = 7√x'),
          _legendItem(const Color(0xFFFF5722), 'Simpson 1/3'),
        ];
        break;
      case 4:
        items = [
          _legendItem(const Color(0xFF4CAF50), 'Solución Exacta'),
          _legendItem(const Color(0xFFF44336), 'Método de Euler'),
        ];
        break;
      case 5:
        items = [
          _legendItem(const Color(0xFF00BCD4), 'Solución Exacta'),
          _legendItem(const Color(0xFFE91E63), 'Runge-Kutta 4'),
        ];
        break;
    }

    return Wrap(spacing: 16, runSpacing: 8, children: items);
  }

  Widget _legendItem(Color color, String label) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(width: 20, height: 3, color: color),
        const SizedBox(width: 6),
        Text(label, style: const TextStyle(fontSize: 11)),
      ],
    );
  }

  Widget _buildControles() {
    int maxIterations = _getMaxIterations();

    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        IconButton(
          icon: const Icon(Icons.restart_alt),
          onPressed: _reset,
          tooltip: 'Reiniciar',
          color: const Color(0xFF4CAF50),
        ),
        IconButton(
          icon: const Icon(Icons.skip_previous),
          onPressed: _currentIteration > 0 ? _previousIteration : null,
          tooltip: 'Anterior',
        ),
        IconButton(
          icon: Icon(_isPlaying ? Icons.stop : Icons.play_arrow),
          onPressed: () {
            if (_isPlaying) {
              _stopAnimation();
            } else {
              _playAnimation(maxIterations);
            }
          },
          tooltip: _isPlaying ? 'Detener' : 'Reproducir',
          color: const Color(0xFF4CAF50),
        ),
        IconButton(
          icon: const Icon(Icons.skip_next),
          onPressed: _currentIteration < maxIterations
              ? () => _nextIteration(maxIterations)
              : null,
          tooltip: 'Siguiente',
        ),
      ],
    );
  }

  int _getMaxIterations() {
    switch (widget.problemaId) {
      case 1:
        return 12;
      case 2:
        return 12;
      case 3:
        return 8;
      case 4:
        return 10;
      case 5:
        return 10;
      default:
        return 10;
    }
  }

  // PROBLEMA 1: Derivadas Numéricas
  Widget _graficoProblema1() {
    List<FlSpot> spots = [];
    for (double x = math.pi / 4; x <= 3 * math.pi / 4; x += 0.05) {
      double y = math.sqrt(x) * math.cos(x);
      spots.add(FlSpot(x, y));
    }

    // Puntos de evaluación hasta la iteración actual
    List<FlSpot> evalPoints = [];
    double a = math.pi / 4;
    double b = 3 * math.pi / 4;
    int n = 12;
    double h = (b - a) / (n - 1);

    for (int i = 0; i <= math.min(_currentIteration, n - 1); i++) {
      double x = a + i * h;
      double y = math.sqrt(x) * math.cos(x);
      evalPoints.add(FlSpot(x, y));
    }

    return LineChart(
      LineChartData(
        gridData: FlGridData(show: true, drawVerticalLine: true),
        titlesData: FlTitlesData(
          leftTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 40),
          ),
          bottomTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 30),
          ),
          rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
          topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
        ),
        borderData: FlBorderData(show: true),
        lineBarsData: [
          LineChartBarData(
            spots: spots,
            isCurved: true,
            color: const Color(0xFF4CAF50),
            barWidth: 3,
            dotData: FlDotData(show: false),
          ),
          if (evalPoints.isNotEmpty)
            LineChartBarData(
              spots: evalPoints,
              isCurved: false,
              color: const Color(0xFFFF9800),
              barWidth: 0,
              dotData: FlDotData(
                show: true,
                getDotPainter: (spot, percent, barData, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: const Color(0xFFFF9800),
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
        ],
      ),
    );
  }

  // PROBLEMA 2: Trapecio
  Widget _graficoProblema2() {
    List<FlSpot> spots = [];
    for (double x = 0; x <= 2; x += 0.05) {
      double y = 1 / math.sqrt(9 - x * x);
      spots.add(FlSpot(x, y));
    }

    // Puntos del trapecio hasta la iteración actual
    List<FlSpot> trapezoidPoints = [];
    int n = 12;
    for (int i = 0; i <= math.min(_currentIteration, n); i++) {
      double x = i * (2.0 / n);
      double y = 1 / math.sqrt(9 - x * x);
      trapezoidPoints.add(FlSpot(x, y));
    }

    return LineChart(
      LineChartData(
        gridData: FlGridData(show: true),
        titlesData: FlTitlesData(
          leftTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 40),
          ),
          bottomTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 30),
          ),
          rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
          topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
        ),
        borderData: FlBorderData(show: true),
        lineBarsData: [
          LineChartBarData(
            spots: spots,
            isCurved: true,
            color: const Color(0xFF2196F3),
            barWidth: 2,
            dotData: FlDotData(show: false),
          ),
          if (trapezoidPoints.length > 1)
            LineChartBarData(
              spots: trapezoidPoints,
              isCurved: false,
              color: const Color(0xFFFF9800),
              barWidth: 2,
              dotData: FlDotData(
                show: true,
                getDotPainter: (spot, percent, barData, index) {
                  return FlDotCirclePainter(
                    radius: 4,
                    color: const Color(0xFFFF9800),
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
        ],
      ),
    );
  }

  // PROBLEMA 3: Simpson
  Widget _graficoProblema3() {
    List<FlSpot> spots = [];
    for (double x = 1; x <= 3; x += 0.05) {
      double y = 7 * math.sqrt(x);
      spots.add(FlSpot(x, y));
    }

    // Puntos de Simpson hasta la iteración actual
    List<FlSpot> simpsonPoints = [];
    int n = 8;
    for (int i = 0; i <= math.min(_currentIteration, n); i++) {
      double x = 1 + i * (2.0 / n);
      double y = 7 * math.sqrt(x);
      simpsonPoints.add(FlSpot(x, y));
    }

    return LineChart(
      LineChartData(
        gridData: FlGridData(show: true),
        titlesData: FlTitlesData(
          leftTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 40),
          ),
          bottomTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 30),
          ),
          rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
          topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
        ),
        borderData: FlBorderData(show: true),
        lineBarsData: [
          LineChartBarData(
            spots: spots,
            isCurved: true,
            color: const Color(0xFF9C27B0),
            barWidth: 2,
            dotData: FlDotData(show: false),
          ),
          if (simpsonPoints.length > 1)
            LineChartBarData(
              spots: simpsonPoints,
              isCurved: true,
              color: const Color(0xFFFF5722),
              barWidth: 2,
              dotData: FlDotData(
                show: true,
                getDotPainter: (spot, percent, barData, index) {
                  // Puntos impares en un color, pares en otro
                  Color dotColor = index % 2 == 0
                      ? const Color(0xFFFF5722)
                      : const Color(0xFF4CAF50);
                  return FlDotCirclePainter(
                    radius: 5,
                    color: dotColor,
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
        ],
      ),
    );
  }

  // PROBLEMA 4: Euler
  Widget _graficoProblema4() {
    // Solución exacta
    List<FlSpot> exactSpots = [];
    for (double x = 0; x <= 3; x += 0.1) {
      double y = math.cos(x) + 2;
      exactSpots.add(FlSpot(x, y));
    }

    // Aproximación Euler hasta la iteración actual
    List<FlSpot> eulerSpots = [];
    double x = 0;
    double y = 3;
    double h = 0.3;
    eulerSpots.add(FlSpot(x, y));

    for (int i = 0; i < math.min(_currentIteration, 10); i++) {
      y = y + h * (math.cos(x) * math.sin(x) + 2 * y);
      x = x + h;
      eulerSpots.add(FlSpot(x, y));
    }

    return LineChart(
      LineChartData(
        gridData: FlGridData(show: true),
        titlesData: FlTitlesData(
          leftTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 50),
          ),
          bottomTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 30),
          ),
          rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
          topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
        ),
        borderData: FlBorderData(show: true),
        lineBarsData: [
          LineChartBarData(
            spots: exactSpots,
            isCurved: true,
            color: const Color(0xFF4CAF50),
            barWidth: 2,
            dotData: FlDotData(show: false),
          ),
          if (eulerSpots.isNotEmpty)
            LineChartBarData(
              spots: eulerSpots,
              isCurved: false,
              color: const Color(0xFFF44336),
              barWidth: 2,
              dotData: FlDotData(
                show: true,
                getDotPainter: (spot, percent, barData, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: const Color(0xFFF44336),
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
        ],
      ),
    );
  }

  // PROBLEMA 5: Runge-Kutta
  Widget _graficoProblema5() {
    // Solución exacta
    List<FlSpot> exactSpots = [];
    for (double x = 4; x <= 5; x += 0.05) {
      double y = 3 * x + 2 * math.exp(-x);
      exactSpots.add(FlSpot(x, y));
    }

    // Aproximación RK4 hasta la iteración actual
    List<FlSpot> rk4Spots = [];
    double x = 4;
    double y = 12.0366;
    double h = 0.1;
    rk4Spots.add(FlSpot(x, y));

    for (int i = 0; i < math.min(_currentIteration, 10); i++) {
      double k1 = 3 - 12 * x + 10 * math.exp(x) + 4 * y;
      double k2 =
          3 -
          12 * (x + h / 2) +
          10 * math.exp(x + h / 2) +
          4 * (y + h * k1 / 2);
      double k3 =
          3 -
          12 * (x + h / 2) +
          10 * math.exp(x + h / 2) +
          4 * (y + h * k2 / 2);
      double k4 = 3 - 12 * (x + h) + 10 * math.exp(x + h) + 4 * (y + h * k3);

      y = y + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4);
      x = x + h;
      rk4Spots.add(FlSpot(x, y));
    }

    return LineChart(
      LineChartData(
        gridData: FlGridData(show: true),
        titlesData: FlTitlesData(
          leftTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 50),
          ),
          bottomTitles: AxisTitles(
            sideTitles: SideTitles(showTitles: true, reservedSize: 30),
          ),
          rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
          topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
        ),
        borderData: FlBorderData(show: true),
        lineBarsData: [
          LineChartBarData(
            spots: exactSpots,
            isCurved: true,
            color: const Color(0xFF00BCD4),
            barWidth: 2,
            dotData: FlDotData(show: false),
          ),
          if (rk4Spots.isNotEmpty)
            LineChartBarData(
              spots: rk4Spots,
              isCurved: false,
              color: const Color(0xFFE91E63),
              barWidth: 2,
              dotData: FlDotData(
                show: true,
                getDotPainter: (spot, percent, barData, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: const Color(0xFFE91E63),
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
        ],
      ),
    );
  }
}
