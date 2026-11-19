# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Autoescuela(models.Model):
    
    ## Nombre y descripcion 
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'
    
    # Datos de esta autoescuela
    name = fields.Char(string="Nombre")
    domicilio = fields.Char(string="Domicilio")
    localidad = fields.Char(string="Localidad")
    provincia = fields.Char(string="Provincia")
    contacto = fields.Char(string="Contacto")
    
    
    

