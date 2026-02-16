from odoo import models, fields, api, _
import json

class Project(models.Model):
    _inherit = 'project.project'

    analytic_line_count = fields.Integer(compute='_compute_analytic_line_count')
    purchase_line_count = fields.Integer(compute='_compute_purchase_line_count')

    def _compute_analytic_line_count(self):
        for project in self:
            if project.analytic_account_id:
                project.analytic_line_count = self.env['account.analytic.line'].search_count([
                    ('account_id', '=', project.analytic_account_id.id)
                ])
            else:
                project.analytic_line_count = 0

    def _compute_purchase_line_count(self):
        for project in self:
            if project.analytic_account_id:
                # In Odoo 18 analytic_distribution is a JSONB field
                domain = [('analytic_distribution', 'ilike', '"%s"' % project.analytic_account_id.id)]
                project.purchase_line_count = self.env['purchase.order.line'].search_count(domain)
            else:
                project.purchase_line_count = 0

    def action_view_analytic_lines_custom(self):
        self.ensure_one()
        return {
            'name': _('Analytic Lines'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.analytic.line',
            'view_mode': 'list,form',
            'domain': [('account_id', '=', self.analytic_account_id.id)],
            'context': {'default_account_id': self.analytic_account_id.id},
            'target': 'current',
        }

    def action_view_purchase_order_lines_custom(self):
        self.ensure_one()
        analytic_id = str(self.analytic_account_id.id)
        return {
            'name': _('Purchase Order Lines (Analytic)'),
            'type': 'ir.actions.act_window',
            'res_model': 'purchase.order.line',
            'view_mode': 'list,form',
            'views': [(self.env.ref('project1.view_purchase_order_line_project_tree').id, 'list'), (False, 'form')],
            'domain': [('analytic_distribution', 'ilike', '"%s"' % analytic_id)],
            'target': 'current',
        }