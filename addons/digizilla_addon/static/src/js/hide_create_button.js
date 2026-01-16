/** @odoo-module **/

import { FormController } from "@web/views/form/form_controller";
import { patch } from "@web/core/utils/patch";

patch(FormController.prototype, {
    setup() {
        super.setup(...arguments);
    },
    
    get className() {
        let className = super.className;
        if (this.props.resModel === 'digizilla.digizilla') {
            className += ' o_digizilla_form_view';
        }
        return className;
    }
});

// Alternative approach: Use CSS to hide the create button
if (typeof document !== 'undefined') {
    const style = document.createElement('style');
    style.textContent = `
        .o_digizilla_form_view .o_form_button_create {
            display: none !important;
        }
        .o_form_view[data-model="digizilla.digizilla"] .o_form_button_create {
            display: none !important;
        }
    `;
    document.head.appendChild(style);
}
