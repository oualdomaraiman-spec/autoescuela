
# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date


# Modelo Autoescuela
class Autoescuela(models.Model):

    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las caracteristicas de una autoescuela'

    # Datos de la autoescuela
    name = fields.Char(string="Nombre")
    domicilio = fields.Char(string="Domicilio")
    localidad = fields.Char(string="Localidad")
    provincia = fields.Char(string="Provincia")

    # Relaciones con otros modelos
    examen_ids = fields.Many2many('autoescuela.examen','autoescuela_examen_rel','autoescuela_id','examen_id',string="Examenes")
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string="Profesores")
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string="Alumnos")
    contacto = fields.Char(string="Contacto")


# Modelo Profesor
class Profesor(models.Model):

    _name = 'autoescuela.profesor'
    _description = 'Permite definir las caracteristicas de un profesor'

    # Datos del profesor
    name = fields.Char(string="Nombre y apellidos")
    dni = fields.Char(string="DNI")
    coche = fields.Char(string="Coche")
    matricula = fields.Char(string="Matricula")

    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string="Autoescuela")
    incorporacion = fields.Date(string="Fecha de incorporacion")
    antiguedad = fields.Integer(string="Antiguedad", compute="_calcular_antiguedad")

    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string="Alumnos")

    # Calculamos los años que lleva trabajando el profesor //funcion entendida 
    @api.depends('incorporacion')
    def _calcular_antiguedad(self):
        for profesor in self:
            if profesor.incorporacion:
                hoy = date.today()
                anios = hoy.year - profesor.incorporacion.year

                if hoy.month < profesor.incorporacion.month:
                    anios = anios - 1
                elif hoy.month == profesor.incorporacion.month:
                    if hoy.day < profesor.incorporacion.day:
                        anios = anios - 1

                profesor.antiguedad = anios
            else:
                profesor.antiguedad = 0


# Modelo Alumno
class Alumno(models.Model):

    _name = 'autoescuela.alumno'
    _description = 'Permite definir las caracteristicas de un alumno'

    # Datos del alumno
    name = fields.Char(string="Nombre y apellidos")
    dni = fields.Char(string="DNI")

    # Relaciones del alumno
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string="Autoescuela")
    profesor_id = fields.Many2one('autoescuela.profesor', string="Profesor")
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string="Examenes")

    domicilio = fields.Char(string="Domicilio")
    matricula = fields.Char(string="Matricula")


# Modelo Examen
class Examen(models.Model):

    _name = 'autoescuela.examen'
    _description = 'Permite definir los examenes de conducir'

    # Datos del examen
    name = fields.Char(string="Codigo del examen", readonly=True, default="Autogenerado")
    fecha = fields.Date(string="Fecha del examen")

    # Relaciones del examen
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela','autoescuela_examen_rel','examen_id','autoescuela_id',string="Autoescuelas")
    alumno_id = fields.Many2one('autoescuela.alumno', string="Alumno")

    # Moneda y precio del examen
    moneda_id = fields.Many2one('res.currency',string="Moneda",default=lambda self: self.env.ref('base.EUR'))
    precio = fields.Monetary(string="Precio del examen", currency_field="moneda_id")

    clases = fields.Integer(string="Numero de clases")
    carnet = fields.Char(string="Carnet",help="Tipos de carnet: AM, A1, A2, A, B, C, D")
    aprobado = fields.Boolean(string="Aprobado", default=False)
