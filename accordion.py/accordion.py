import os

#path
REPO_ROOT = r"C:\Users\swetha.a\AEM-PROJECT\Xerago-theme\xerago-theme"
APPS_BASE = os.path.join(REPO_ROOT, "ui.apps", "src", "main", "content", "jcr_root", "apps", "xeragotheme", "components")

COMPONENT_NAME = "Accordion"
COMPONENT_PATH = os.path.join(APPS_BASE, COMPONENT_NAME)

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    # 1) Component def
    write_file(
        os.path.join(COMPONENT_PATH, ".content.xml"),
        """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0" xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:Component"
    jcr:title="ShadCN Accordion"
    componentGroup="Xerago Theme - Content"/>"""
    )

    # 2) Edit config
    write_file(
        os.path.join(COMPONENT_PATH, "_cq_editConfig.xml"),
        """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0" xmlns:nt="http://www.jcp.org/jcr/nt/1.0"
    cq:inherit="{Boolean}true"
    jcr:primaryType="cq:EditConfig">
    <cq:inplaceEditing
        jcr:primaryType="cq:InplaceEditingConfig"
        active="{Boolean}false"/>
</jcr:root>
"""
    )

    # 3) Dialogtitle/content)
    write_file(
        os.path.join(COMPONENT_PATH, "_cq_dialog", ".content.xml"),
        """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root
    xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
    xmlns:cq="http://www.day.com/jcr/cq/1.0"
    xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="nt:unstructured"
    sling:resourceType="cq/gui/components/authoring/dialog"
    jcr:title="ShadCN Accordion">
  <content
      jcr:primaryType="nt:unstructured"
      sling:resourceType="granite/ui/components/coral/foundation/container">
    <items jcr:primaryType="nt:unstructured">
      <accordion
          jcr:primaryType="nt:unstructured"
          jcr:title="Items"
          sling:resourceType="granite/ui/components/coral/foundation/form/multifield"
          composite="{Boolean}true"
          fieldLabel="Accordion Items">
        <field
            jcr:primaryType="nt:unstructured"
            sling:resourceType="granite/ui/components/coral/foundation/container">
          <items jcr:primaryType="nt:unstructured">
            <title
                jcr:primaryType="nt:unstructured"
                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                fieldLabel="Title"
                name="./title"/>
            <content
                jcr:primaryType="nt:unstructured"
                sling:resourceType="granite/ui/components/coral/foundation/form/textarea"
                fieldLabel="Content"
                name="./content"/>
            <expanded
                jcr:primaryType="nt:unstructured"
                sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
                text="Expanded by default"
                name="./expanded"
                value="{Boolean}false"/>
          </items>
        </field>
      </accordion>
    </items>
  </content>
</jcr:root>
"""
    )

    # 4) HTL
    write_file(
        os.path.join(COMPONENT_PATH, "accordion-shadcn.html"),
        """<sly data-sly-use.clientlib="/libs/granite/sightly/templates/clientlib.html"
     data-sly-call="{clientlib.css @ categories='xeragotheme.accordion-shadcn'}" />
<sly data-sly-call="{clientlib.js  @ categories='xeragotheme.accordion-shadcn'}" />

<div class="shadcn-accordion" data-accordion>
  <sly data-sly-list.item="${resource.getChildren}">
    <sly data-sly-test="${item.name == 'item' || item.valueMap.title}">
      <details class="shadcn-acc-item" data-item ${item.valueMap.expanded ? 'open' : ''}>
        <summary class="shadcn-acc-trigger" data-trigger>
          ${item.valueMap.title}
        </summary>
        <div class="shadcn-acc-content" data-content>
          ${item.valueMap.content}
        </div>
      </details>
    </sly>
  </sly>
</div>
"""
    )

    # 5) Clientlibs
    write_file(
        os.path.join(COMPONENT_PATH, "clientlibs", ".content.xml"),
        """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:ClientLibraryFolder"
    allowProxy="{Boolean}true"
    categories="[xeragotheme.accordion-shadcn]"/>"""
    )

    write_file(
        os.path.join(COMPONENT_PATH, "clientlibs", "css.txt"),
        "#base=accordion-shadcn\n\naccordion.css\n"
    )
    write_file(
        os.path.join(COMPONENT_PATH, "clientlibs", "js.txt"),
        "#base=accordion-shadcn\n\naccordion.js\n"
    )

    write_file(
        os.path.join(COMPONENT_PATH, "clientlibs", "accordion.css"),
        """/* ShadCN-like Accordion */
.shadcn-acc-item {
  border:1px solid #e5e7eb; border-radius:.5rem; margin:.5rem 0; overflow:hidden;
  background:#fff;
}
.shadcn-acc-trigger {
  cursor:pointer; padding:.75rem 1rem; font:600 14px/1.3 system-ui; list-style:none; outline:none;
}
.shadcn-acc-trigger::-webkit-details-marker { display:none; }
.shadcn-acc-trigger::marker { content:""; }
.shadcn-acc-content { padding:.5rem 1rem 1rem 1rem; color:#374151; font:400 14px/1.5 system-ui; }
"""
    )

    write_file(
        os.path.join(COMPONENT_PATH, "clientlibs", "accordion.js"),
        """(function(){
  function qa(sel, root){return Array.prototype.slice.call((root||document).querySelectorAll(sel));}
  qa('[data-accordion]').forEach(function(host){
    qa('[data-item]', host).forEach(function(item){
      var summary = item.querySelector('[data-trigger]');
      if (!summary) return;
      summary.addEventListener('click', function(){
        // optional: close siblings if you want single-open behavior
        // qa('[data-item][open]', host).forEach(function(openItem){
        //   if (openItem !== item) openItem.removeAttribute('open');
        // });
      });
    });
  });
})();
"""
    )

    print("Accordion component created at:", COMPONENT_PATH)
    print("Now build the project and allow it in the template policy (Xerago Theme - Content / ShadCN Accordion).")

if __name__ == "__main__":
    main()
