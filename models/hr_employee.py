
from odoo import api, fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    private_l10n_mm_district_id = fields.Many2one('res.district', groups="hr.group_hr_user")
    private_l10n_mm_township_id = fields.Many2one('res.township', groups="hr.group_hr_user")
    private_l10n_mm_town_id = fields.Many2one('res.town', groups="hr.group_hr_user")
    private_l10n_mm_ward_id = fields.Many2one('res.ward', groups="hr.group_hr_user")
    private_l10n_mm_pcode = fields.Char(groups="hr.group_hr_user")
    private_l10n_mm_is_myanmar = fields.Boolean(compute='_compute_private_l10n_mm_is_myanmar')

    @api.depends('private_country_id')
    def _compute_private_l10n_mm_is_myanmar(self):
        mm = self.env.ref('base.mm', raise_if_not_found=False)
        for emp in self:
            emp.private_l10n_mm_is_myanmar = mm and emp.private_country_id == mm
