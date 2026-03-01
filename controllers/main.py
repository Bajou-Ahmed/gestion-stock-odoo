from odoo import http
from odoo.http import request

class StockWebsite(http.Controller):

    @http.route('/stock', type='http', auth='public', website=True)
    def liste_produits(self, **kwargs):
        produits = request.env['gestion.produit'].sudo().search([
            ('actif', '=', True)
        ])
        return request.render('gestion_stock.template_liste_produits', {
            'produits': produits,
        })

    @http.route('/stock/<int:produit_id>', type='http', auth='public', website=True)
    def detail_produit(self, produit_id, **kwargs):
        produit = request.env['gestion.produit'].sudo().browse(produit_id)
        if not produit.exists():
            return request.not_found()
        return request.render('gestion_stock.template_detail_produit', {
            'produit': produit,
        })