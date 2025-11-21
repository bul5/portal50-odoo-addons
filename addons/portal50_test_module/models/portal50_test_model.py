# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class Portal50TestModel(models.Model):
    _name = 'portal50.test.model'

    name = fields.Char(string='name')
    description = fields.Text(string='description')
