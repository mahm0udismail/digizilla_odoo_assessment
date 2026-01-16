/** @odoo-module **/

import { FormController } from "@web/views/form/form_controller";
import { formView } from "@web/views/form/form_view";
import { registry } from "@web/core/registry";

export class DigizillaFormController extends FormController {
    setup() {
        super.setup();
    }
}

export const digizillaFormView = {
    ...formView,
    Controller: DigizillaFormController,
    buttonTemplate: "digizilla_addon.FormView.Buttons",
};

registry.category("views").add("digizilla_form", digizillaFormView);