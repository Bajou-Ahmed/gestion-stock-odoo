from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Produit(models.Model):
    _name = 'gestion.produit'
    _description = 'Produit en stock'
    _order = 'name asc'

    name        = fields.Char(string='Nom du produit', required=True)
    reference   = fields.Char(string='Référence')
    description = fields.Text(string='Description')
    prix        = fields.Float(string='Prix (DH)')
    quantite    = fields.Integer(string='Quantité en stock')
    categorie   = fields.Selection([
        ('electronique', 'Électronique'),
        ('alimentaire', 'Alimentaire'),
        ('vetement',    'Vêtement'),
        ('autre',       'Autre'),
    ], string='Catégorie', default='autre')
    actif = fields.Boolean(string='Actif', default=True)

    etat = fields.Char(
        string='État du stock',
        compute='_compute_etat'
    )

    @api.depends('quantite')
    def _compute_etat(self):
        for p in self:
            if p.quantite <= 0:
                p.etat = 'Rupture'
            elif p.quantite < 10:
                p.etat = 'Stock faible'
            else:
                p.etat = 'Disponible'

    @api.constrains('prix')
    def _check_prix(self):
        for p in self:
            if p.prix < 0:
                raise ValidationError("Le prix ne peut pas être négatif !")

    @api.constrains('quantite')
    def _check_quantite(self):
        for p in self:
            if p.quantite < 0:
                raise ValidationError("La quantité ne peut pas être négative !")


