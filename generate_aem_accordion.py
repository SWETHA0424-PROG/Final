import os

BASE = r'ui.apps/src/main/content/jcr_root/apps/accordion/components/accordion'
CLIENTLIBS = r'ui.apps/src/main/content/jcr_root/apps/accordion/components/accordion/clientlibs'
JAVA = r'core/src/main/java/com/theme/models'

def ensure_dirs():
    os.makedirs(f'{BASE}/_cq_dialog', exist_ok=True)
    os.makedirs(CLIENTLIBS, exist_ok=True)
    os.makedirs(JAVA, exist_ok=True)

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def comp_content_xml():
    return '''<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
          xmlns:jcr="http://www.jcp.org/jcr/1.0"
          xmlns:nt="http://www.jcp.org/jcr/nt/1.0"
          jcr:primaryType="cq:Component"
          jcr:title="Accordion"
          componentGroup="Custom Components"
          sling:resourceSuperType="core/wcm/components/container/v1/container"/>
'''

def dialog_content_xml():
    return '''<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
          xmlns:jcr="http://www.jcp.org/jcr/1.0"
          xmlns:nt="http://www.jcp.org/jcr/nt/1.0"
          jcr:primaryType="nt:unstructured"
          jcr:title="Accordion"
          sling:resourceType="cq/gui/components/authoring/dialog">
  <content jcr:primaryType="nt:unstructured"
           sling:resourceType="granite/ui/components/coral/foundation/container">
    <items jcr:primaryType="nt:unstructured">
      <accordion jcr:primaryType="nt:unstructured"
                 sling:resourceType="granite/ui/components/coral/foundation/form/multifield"
                 fieldLabel="Accordion Items"
                 composite="true"
                 name="./items">
        <field jcr:primaryType="nt:unstructured"
               sling:resourceType="granite/ui/components/coral/foundation/form/fieldset">
          <items jcr:primaryType="nt:unstructured">
            <title jcr:primaryType="nt:unstructured"
                   fieldLabel="Title"
                   name="./title"
                   sling:resourceType="granite/ui/components/coral/foundation/form/textfield"/>
            <content jcr:primaryType="nt:unstructured"
                     fieldLabel="Content"
                     name="./content"
                     sling:resourceType="granite/ui/components/coral/foundation/form/textarea"/>
          </items>
        </field>
      </accordion>
    </items>
  </content>
</jcr:root>
'''

def comp_html():
    return '''<div class="accordion" data-sly-list.item="${accordion.items}">
  <button class="accordion-header">${item.title @ context='html'}</button>
  <div class="accordion-content">${item.content @ context='html'}</div>
</div>
'''

def clientlib_css():
    return '''.accordion-header {
  font-size: 1.2em;
  margin: 1em 0;
  cursor: pointer;
  background: #eee;
  border: 2px solid #888;
  border-radius: 6px;
  padding: 0.5em 1em;
}
.accordion-content {
  display: none;
  margin-bottom: 1em;
}
.accordion-header.active + .accordion-content {
  display: block;
}
'''

def clientlib_js():
    return '''document.querySelectorAll('.accordion-header').forEach(btn => {
  btn.addEventListener('click', function() {
    this.classList.toggle('active');
    let content = this.nextElementSibling;
    if (content.style.display === 'block') {
      content.style.display = 'none';
    } else {
      content.style.display = 'block';
    }
  });
});
'''

def java_model():
    return '''package com.theme.models;

import com.adobe.cq.export.json.ComponentExporter;
import com.adobe.cq.wcm.core.components.models.Container;
import org.apache.sling.api.resource.Resource;
import org.apache.sling.models.annotations.Model;
import org.apache.sling.models.annotations.DefaultInjectionStrategy;
import org.apache.sling.models.annotations.injectorspecific.Self;

@Model(
    adaptables = Resource.class,
    adapters = { Accordion.class, ComponentExporter.class },
    resourceType = Accordion.RESOURCE_TYPE,
    defaultInjectionStrategy = DefaultInjectionStrategy.OPTIONAL
)
public class Accordion implements Container {
    static final String RESOURCE_TYPE = "accordion/components/accordion";

    @Self
    private Resource resource;

    // Add getters for items, title, content as needed
}
'''

def main():
    ensure_dirs()
    write_file(f'{BASE}/.content.xml', comp_content_xml())
    write_file(f'{BASE}/_cq_dialog/.content.xml', dialog_content_xml())
    write_file(f'{BASE}/accordion.html', comp_html())
    write_file(f'{CLIENTLIBS}/accordion.css', clientlib_css())
    write_file(f'{CLIENTLIBS}/accordion.js', clientlib_js())
    write_file(f'{CLIENTLIBS}/css.txt', 'accordion.css')
    write_file(f'{CLIENTLIBS}/js.txt', 'accordion.js')
    write_file(f'{JAVA}/Accordion.java', java_model())
    print('Accordion component files generated!')

if __name__ == '__main__':
    main()
