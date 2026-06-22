import 'package:flutter/material.dart';
import 'package:workmanager/workmanager.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'background_service.dart';

final FlutterLocalNotificationsPlugin notificationsPlugin =
    FlutterLocalNotificationsPlugin();

final GlobalKey<NavigatorState> navigatorKey = GlobalKey<NavigatorState>();

Future<void> _abrirPantallaSegunPayload(String? payload) async {
  if (payload == detalleSyncPayload) {
    navigatorKey.currentState?.push(
      MaterialPageRoute(builder: (_) => const DetalleNotificacionPage()),
    );
  }
}

@pragma('vm:entry-point')
void notificationTapBackground(NotificationResponse notificationResponse) {}

Future<void> _initNotifications() async {
  const androidSettings = AndroidInitializationSettings('@mipmap/ic_launcher');
  await notificationsPlugin.initialize(
    const InitializationSettings(android: androidSettings),
    onDidReceiveNotificationResponse: (response) async {
      await _abrirPantallaSegunPayload(response.payload);
    },
    onDidReceiveBackgroundNotificationResponse: notificationTapBackground,
  );
  await notificationsPlugin
      .resolvePlatformSpecificImplementation<
          AndroidFlutterLocalNotificationsPlugin>()
      ?.requestNotificationsPermission();

  final androidPlugin = notificationsPlugin
      .resolvePlatformSpecificImplementation<
          AndroidFlutterLocalNotificationsPlugin>();
  await androidPlugin?.createNotificationChannel(
    const AndroidNotificationChannel(
      'canal_recordatorios_rapidos',
      'Recordatorios rapidos',
      description: 'Notificaciones de accion inmediata',
      importance: Importance.max,
    ),
  );
  await androidPlugin?.createNotificationChannel(
    const AndroidNotificationChannel(
      'canal_recordatorios_planeados',
      'Recordatorios planeados',
      description: 'Notificaciones programadas con mas contexto',
      importance: Importance.defaultImportance,
    ),
  );
}

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Workmanager().initialize(callbackDispatcher, isInDebugMode: true);
  await _initNotifications();
  runApp(const MyApp());
}

// ── MyApp ──────────────────────────────────────────────
class MyApp extends StatelessWidget {
  const MyApp({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    navigatorKey: navigatorKey,
    debugShowCheckedModeBanner: false,
    title: 'Tareas background',
    theme: ThemeData(
      colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF7B61FF)),
      scaffoldBackgroundColor: const Color(0xFFF3F5FF),
      useMaterial3: true,
    ),
    home: const HomePage(),
  );
}

// ── HomePage ───────────────────────────────────────────
class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  bool _syncActivo = false;
  int _logCounter = 0;
  final List<String> _logs = [];

  void _log(String msg) {
    final hora = TimeOfDay.now().format(context);
    final numero = (++_logCounter).toString().padLeft(2, '0');
    setState(() => _logs.insert(0, '#$numero  •  $hora  •  $msg'));
  }

  Future<void> _toggleSync() async {
    if (_syncActivo) {
      await Workmanager().cancelAll();
      _log('🛑 Sync periodico pausado');
    } else {
      await registrarTareaPeriodica();
      _log('🟣 Sync periodico activo cada 15 min');
    }
    setState(() => _syncActivo = !_syncActivo);
  }

  Future<void> _ejecutarAhora() async {
    await ejecutarAhora();
    _log('⚡ Tarea instantanea enviada');
  }

  Future<void> _programarNotif(int segundos, {required bool esRapida}) async {
    await Future.delayed(Duration(seconds: segundos));
    final channelId =
        esRapida ? 'canal_recordatorios_rapidos' : 'canal_recordatorios_planeados';
    final channelName = esRapida ? 'Recordatorios rapidos' : 'Recordatorios planeados';
    await notificationsPlugin.show(
      DateTime.now().millisecondsSinceEpoch ~/ 1000,
      esRapida ? '💜 Noti rapida' : '🩵 Noti programada',
      'Recordatorio activado en $segundos segundos',
      NotificationDetails(
        android: AndroidNotificationDetails(
          channelId,
          channelName,
          channelDescription: 'Canales creativos para recordatorios de la app',
          importance: Importance.max,
          priority: Priority.high,
          playSound: true,
          enableVibration: true,
          icon: '@mipmap/ic_launcher',
        ),
      ),
      payload: detalleSyncPayload,
    );
    _log(esRapida
        ? '💜 Recordatorio rapido enviado en $segundos s'
        : '🩵 Recordatorio planeado enviado en $segundos s');
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(scrolledUnderElevation: 0, elevation: 0,
      backgroundColor: const Color(0xFFF3F5FF), centerTitle: true,
      title: const Text('💜 Tareas background',
        style: TextStyle(color: Colors.black87, fontWeight: FontWeight.w700))),
    body: SingleChildScrollView(
      padding: const EdgeInsets.fromLTRB(18, 8, 18, 24),
      child: Column(children: [
        _buildHeader(),
        const SizedBox(height: 18),
        _buildStatusCard(),
        const SizedBox(height: 18),
        _buildCard(title: 'Sincronizacion Nebula',
          subtitle: 'Controla procesos automaticos en segundo plano.',
          icon: Icons.auto_awesome_rounded, color: const Color(0xFF7B61FF),
          child: Column(children: [
            _button(_syncActivo ? 'Pausar Sync' : 'Activar Sync Morado',
              _syncActivo ? Icons.pause_circle_rounded : Icons.sync_rounded,
              _syncActivo ? Colors.red.shade400 : const Color(0xFF7B61FF), _toggleSync),
            const SizedBox(height: 12),
            _buttonOutline('Lanzar prueba ahora',
              Icons.bolt_rounded, _ejecutarAhora),
          ])),
        const SizedBox(height: 18),
        _buildCard(title: 'Notificaciones Creativas',
          subtitle: 'Usa canales rapidos y planeados con estilo neon.',
          icon: Icons.notifications_active_rounded, color: const Color(0xFF37B8FF),
          child: Column(children: [
            _button('Noti rapida en 10 segundos', Icons.flash_on_rounded,
              const Color(0xFF7B61FF), () => _programarNotif(10, esRapida: true)),
            const SizedBox(height: 12),
            _buttonOutline('Noti planeada en 1 minuto', Icons.schedule_rounded,
              () => _programarNotif(60, esRapida: false)),
          ])),
        const SizedBox(height: 18),
        _buildCard(title: 'Log Estelar',
          subtitle: 'Aqui aparece cada accion con hora y estilo.',
          icon: Icons.stars_rounded, color: const Color(0xFF7B61FF),
          child: SizedBox(
            height: 240,
            child: _logs.isEmpty
                ? Center(
                    child: Text(
                      'Toca un boton para comenzar el historial ✨',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        color: Colors.grey.shade600,
                        fontSize: 14,
                        height: 1.4,
                      ),
                    ),
                  )
                : ListView.separated(
                    itemCount: _logs.length,
                    separatorBuilder: (_, __) => const SizedBox(height: 8),
                    itemBuilder: (_, i) => Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 12,
                        vertical: 10,
                      ),
                      decoration: BoxDecoration(
                        color: const Color(0xFFEFF6FF),
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: const Color(0xFFD0D9FF)),
                      ),
                      child: Text(
                        _logs[i],
                        style: const TextStyle(
                          fontSize: 13,
                          fontFamily: 'monospace',
                          color: Colors.black87,
                        ),
                      ),
                    ),
                  ),
          ),
        ),
      ]),
    ),
  );

  Widget _buildHeader() => Container(
    width: double.infinity, padding: const EdgeInsets.all(20),
    decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(26),
      boxShadow: [BoxShadow(color: Colors.black.withValues(alpha: 0.08), blurRadius: 18, offset: const Offset(0,6))]),
    child: Row(children: [
      Container(width: 68, height: 68,
        decoration: BoxDecoration(color: const Color(0xFFE9E2FF), borderRadius: BorderRadius.circular(20)),
        child: const Icon(Icons.rocket_launch_rounded, color: Color(0xFF7B61FF), size: 36)),
      const SizedBox(width: 14),
      const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('Nebula Sync en accion 🚀',
          style: TextStyle(fontSize: 19, fontWeight: FontWeight.w700, color: Colors.black87)),
        SizedBox(height: 6),
        Text('Notificaciones moradas y celestes con tareas automaticas.',
          style: TextStyle(fontSize: 13, color: Colors.grey, height: 1.35)),
      ])),
    ]),
  );

  Widget _buildStatusCard() => Container(
    width: double.infinity, padding: const EdgeInsets.all(18),
    decoration: BoxDecoration(
      gradient: const LinearGradient(colors: [Color(0xFF7B61FF), Color(0xFF37B8FF)]),
      borderRadius: BorderRadius.circular(24),
      boxShadow: [BoxShadow(color: const Color(0xFF7B61FF).withValues(alpha: 0.22), blurRadius: 16, offset: const Offset(0,6))]),
    child: Row(children: [
      const CircleAvatar(radius: 24, backgroundColor: Colors.white24,
        child: Icon(Icons.bolt_rounded, color: Colors.white)),
      const SizedBox(width: 12),
      Expanded(child: Text(
        _syncActivo ? 'Estado: sincronizacion morada activa.'
                    : 'Estado: lista para ejecutar tareas y notificaciones neon.',
        style: const TextStyle(color: Colors.white, fontSize: 14, height: 1.4, fontWeight: FontWeight.w500))),
    ]),
  );

  Widget _buildCard({required String title, required String subtitle,
      required IconData icon, required Color color, required Widget child}) =>
    Container(
      width: double.infinity, padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(24),
        boxShadow: [BoxShadow(color: Colors.black.withValues(alpha: 0.08), blurRadius: 18, offset: const Offset(0,6))],
        border: Border.all(color: Colors.grey.shade200)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Container(width: 44, height: 44,
            decoration: BoxDecoration(color: color.withValues(alpha: 0.12), borderRadius: BorderRadius.circular(14)),
            child: Icon(icon, color: color)),
          const SizedBox(width: 12),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700, color: Colors.black87)),
            Text(subtitle, style: const TextStyle(fontSize: 12.5, color: Colors.grey)),
          ])),
        ]),
        const SizedBox(height: 16),
        child,
      ]),
    );

  Widget _button(String text, IconData icon, Color color, VoidCallback onTap) =>
    SizedBox(width: double.infinity, height: 56,
      child: ElevatedButton.icon(onPressed: onTap,
        icon: Icon(icon, color: Colors.white),
        label: Text(text, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600, fontSize: 15)),
        style: ElevatedButton.styleFrom(elevation: 0, backgroundColor: color,
          foregroundColor: Colors.white,
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)))));

  Widget _buttonOutline(String text, IconData icon, VoidCallback onTap) =>
    SizedBox(width: double.infinity, height: 56,
      child: OutlinedButton.icon(onPressed: onTap,
        icon: Icon(icon, color: Colors.grey.shade800),
        label: Text(text, style: TextStyle(color: Colors.grey.shade800, fontWeight: FontWeight.w600, fontSize: 15)),
        style: OutlinedButton.styleFrom(backgroundColor: Colors.white,
          side: BorderSide(color: Colors.grey.shade300),
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)))));
}

// ── DetalleNotificacionPage ────────────────────────────
class DetalleNotificacionPage extends StatelessWidget {
  const DetalleNotificacionPage({super.key});
  @override
  Widget build(BuildContext context) => Scaffold(
    backgroundColor: const Color(0xFFF3F5FF),
    appBar: AppBar(scrolledUnderElevation: 0, elevation: 0,
      backgroundColor: const Color(0xFFF3F5FF), centerTitle: true,
      title: const Text('Detalle de Notificacion',
        style: TextStyle(color: Colors.black87, fontWeight: FontWeight.w700))),
    body: Center(child: Padding(padding: const EdgeInsets.all(22),
      child: Container(width: double.infinity, padding: const EdgeInsets.all(24),
        decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(26),
          boxShadow: [BoxShadow(color: Colors.black.withValues(alpha: 0.08), blurRadius: 18, offset: const Offset(0,6))]),
        child: const Column(mainAxisSize: MainAxisSize.min, children: [
          CircleAvatar(radius: 34, backgroundColor: Color(0x1A7B61FF),
            child: Icon(Icons.auto_awesome_rounded, color: Color(0xFF7B61FF), size: 40)),
          SizedBox(height: 16),
          Text('Abriste Nebula Sync desde la notificacion ✨', textAlign: TextAlign.center,
            style: TextStyle(fontSize: 20, fontWeight: FontWeight.w700, color: Colors.black87)),
          SizedBox(height: 10),
          Text('Aqui puedes mostrar mensajes importantes, datos sincronizados o informacion del sistema.',
            textAlign: TextAlign.center,
            style: TextStyle(fontSize: 14, color: Colors.grey, height: 1.4)),
        ]),
      ))),
  );
}