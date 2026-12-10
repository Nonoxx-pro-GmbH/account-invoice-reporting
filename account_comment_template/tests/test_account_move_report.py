# Copyright 2017 Simone Rubino - Agile Business Group
# Copyright 2018 Tecnativa - Pedro M. Baeza
<<<<<<< HEAD
# Copyright 2021-2022 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import Command
from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestAccountInvoiceReport(AccountTestInvoicingCommon):
    @classmethod
    def setUpClass(
        cls,
    ):
        super().setUpClass()
        cls.env = cls.env(
            context=dict(
                cls.env.context,
                mail_create_nolog=True,
                mail_create_nosubscribe=True,
                mail_notrack=True,
                no_reset_password=True,
                tracking_disable=True,
            )
        )
        cls.base_comment_model = cls.env["base.comment.template"]
        cls.res_model_id = cls.env.ref("account.model_account_move")
        cls.before_comment = cls._create_comment(cls, "before_lines")
        cls.after_comment = cls._create_comment(cls, "after_lines")
        cls.partner = cls.env["res.partner"].create(
            {
                "name": "Partner Test",
                "base_comment_template_ids": [
                    Command.link(cls.before_comment.id),
                    Command.link(cls.after_comment.id),
                ],
            }
        )
        cls.invoice = cls.init_invoice(
            "out_invoice", partner=cls.partner, products=cls.product_a + cls.product_b
        )
=======
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase


class TestAccountInvoiceReport(TransactionCase):
    at_install = False
    post_install = True

    def setUp(self):
        super(TestAccountInvoiceReport, self).setUp()
        self.base_comment_model = self.env["base.comment.template"]
        self.before_comment = self._create_comment("before_lines")
        self.after_comment = self._create_comment("after_lines")
        self.partner = self.env["res.partner"].create({"name": "Partner Test"})
        self.invoice_model = self.env["account.move"]
        self.invoice = self.invoice_model.create(
            {
                # "move_type": "out_invoice",
                # "journal_id":
                "partner_id": self.partner.id,
                "comment_template1_id": self.before_comment.id,
                "comment_template2_id": self.after_comment.id,
            }
        )

        self.invoice._set_note1()
        self.invoice._set_note2()
>>>>>>> rename module from account_invoice_comment_template to account_comment_template

    def _create_comment(self, position):
        return self.base_comment_model.create(
            {
                "name": "Comment " + position,
<<<<<<< HEAD
                "company_id": self.company_data["company"].id,
                "position": position,
                "text": "Text " + position,
                "models": "account.move",
                "model_ids": [Command.set(self.res_model_id.ids)],
            }
        )

    def test_comments_in_invoice_report(self):
        self.invoice._compute_comment_template_ids()
        res = self.env["ir.actions.report"]._render_qweb_html(
            "account.report_invoice", self.invoice.ids
        )
        self.assertRegex(str(res[0]), self.before_comment.text)
        self.assertRegex(str(res[0]), self.after_comment.text)

    def test_comments_in_invoice(self):
        new_invoice = self.init_invoice(
            "out_invoice",
            partner=self.partner,
            products=self.product_a + self.product_b,
        )
        new_invoice._compute_comment_template_ids()
        self.assertTrue(self.after_comment in new_invoice.comment_template_ids)
        self.assertTrue(self.before_comment in new_invoice.comment_template_ids)
=======
                "position": position,
                "text": "Text " + position,
            }
        )

    def test_comments_in_invoice(self):
        res = (
            self.env["ir.actions.report"]
            ._get_report_from_name("account.report_invoice")
            ._render_qweb_html(self.invoice.ids)
        )
        self.assertRegexpMatches(str(res[0]), self.before_comment.text)
        self.assertRegexpMatches(str(res[0]), self.after_comment.text)

    def test__onchange_partner_id_set_templates_and_notes(self):
        self.partner.property_comment_template_id = self.after_comment.id
        new_invoice = self.env["account.move"].new(
            {
                "partner_id": self.partner.id,
            }
        )
        new_invoice._onchange_partner_id_set_templates_and_notes()
        self.assertEqual(new_invoice.comment_template2_id, self.after_comment)
        self.partner.property_comment_template_id = self.before_comment.id
        new_invoice._onchange_partner_id_set_templates_and_notes()
        self.assertEqual(new_invoice.comment_template1_id, self.before_comment)
>>>>>>> rename module from account_invoice_comment_template to account_comment_template
