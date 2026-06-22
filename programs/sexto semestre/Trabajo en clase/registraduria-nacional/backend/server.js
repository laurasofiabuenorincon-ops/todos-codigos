// backend/server.js
const express = require('express');
const cors = require('cors');
const { Pool } = require('pg');
require('dotenv').config();

const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

// Conexión a PostgreSQL
const pool = new Pool({
  host: process.env.DB_HOST,
  port: process.env.DB_PORT,
  database: process.env.DB_NAME,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD
});

// Ruta: Reporte de Usuarios
// Muestra: País residencia, Ciudad residencia, Nombre completo, Tipo documento, Número documento
app.get('/api/reportes/usuarios', async (req, res) => {
  try {
    const result = await pool.query(`
      SELECT 
        p.PaisResidencia AS pais_residencia,
        p.CiudadResidencia AS ciudad_residencia,
        p.Nombres || ' ' || p.Apellidos AS nombre_completo,
        td.Nombre AS tipo_documento,
        dp.NumeroDocumento AS numero_identificacion
      FROM Persona p
      JOIN DocumentoPersona dp ON p.IdPersona = dp.IdPersona
      JOIN TipoDocumento td ON dp.IdTipoDocumento = td.IdTipo
      ORDER BY p.PaisResidencia, p.CiudadResidencia, p.Nombres
    `);
    res.json(result.rows);
  } catch (err) {
    console.error('Error en reporte de usuarios:', err);
    res.status(500).json({ error: 'Error al obtener el reporte de usuarios' });
  }
});

// Ruta: Reporte Departamental
// Muestra: Departamento residencia, Nombre completo, Sexo
app.get('/api/reportes/departamental', async (req, res) => {
  try {
    const result = await pool.query(`
      SELECT 
        p.DepartamentoResidencia AS departamento_residencia,
        p.Nombres || ' ' || p.Apellidos AS nombre_completo,
        p.Sexo
      FROM Persona p
      ORDER BY p.DepartamentoResidencia, p.Nombres
    `);
    res.json(result.rows);
  } catch (err) {
    console.error('Error en reporte departamental:', err);
    res.status(500).json({ error: 'Error al obtener el reporte departamental' });
  }
});

// Ruta de prueba
app.get('/', (req, res) => {
  res.json({ mensaje: 'API de la Registraduría Nacional - conectada a tu BD' });
});

app.listen(PORT, () => {
  console.log(`✅ Backend corriendo en http://localhost:${PORT}`);
});