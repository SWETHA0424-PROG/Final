import os

# Change this to your local repo path if needed
# This script writes into ui.apps/src/main/content/jcr_root/apps/...
REPO_ROOT = r"C:\Users\swetha.a\AEM-PROJECT\Xerago-theme\xerago-theme"
APPS_BASE = os.path.join(REPO_ROOT, "ui.apps", "src", "main", "content", "jcr_root", "apps", "xeragotheme", "components")

COMPONENT_NAME = "dialog-shadcn"  # you can rename if needed (avoid spaces)
COMPONENT_PATH = os.path.join(APPS_BASE, COMPONENT_NAME)

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    # 1) Component definition
    content_xml = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0" xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:Component"
    jcr:title="ShadCN Dialog"
    componentGroup="Xerago Theme - Content"/>"""
    write_file(os.path.join(COMPONENT_PATH, ".content.xml"), content_xml)

    # 2) Edit config (enables authoring/drag)
    edit_config = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0" xmlns:nt="http://www.jcp.org/jcr/nt/1.0"
    cq:inherit="{Boolean}true"
    jcr:primaryType="cq:EditConfig">
    <cq:inplaceEditing
        jcr:primaryType="cq:InplaceEditingConfig"
        active="{Boolean}false"/>
</jcr:root>
"""
    write_file(os.path.join(COMPONENT_PATH, "_cq_editConfig.xml"), edit_config)

    # 3) Dialog definition
    dialog_xml = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root
    xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
    xmlns:cq="http://www.day.com/jcr/cq/1.0"
    xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="nt:unstructured"
    sling:resourceType="cq/gui/components/authoring/dialog"
    jcr:title="ShadCN Dialog">

  <content
      jcr:primaryType="nt:unstructured"
      sling:resourceType="granite/ui/components/coral/foundation/container">
    <items jcr:primaryType="nt:unstructured">

      <basic
          jcr:primaryType="nt:unstructured"
          jcr:title="Basic"
          sling:resourceType="granite/ui/components/coral/foundation/well">
        <items jcr:primaryType="nt:unstructured">
          <triggerText
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
              fieldLabel="Trigger Button Text"
              name="./triggerText"
              emptyText="Open Dialog"/>
          <title
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
              fieldLabel="Dialog Title"
              name="./title"/>
          <description
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textarea"
              fieldLabel="Dialog Description"
              name="./description"/>
        </items>
      </basic>

      <appearance
          jcr:primaryType="nt:unstructured"
          jcr:title="Appearance &amp; Behavior"
          sling:resourceType="granite/ui/components/coral/foundation/well">
        <items jcr:primaryType="nt:unstructured">
          <size
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/select"
              fieldLabel="Dialog Size"
              name="./size">
            <items jcr:primaryType="nt:unstructured">
              <s1 jcr:primaryType="nt:unstructured" text="Small" value="sm"/>
              <s2 jcr:primaryType="nt:unstructured" text="Default" value="md"/>
              <s3 jcr:primaryType="nt:unstructured" text="Large" value="lg"/>
              <s4 jcr:primaryType="nt:unstructured" text="XL" value="xl"/>
            </items>
          </size>
          <openOnLoad
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
              text="Open on page load"
              name="./openOnLoad"
              value="{Boolean}true"/>
          <dismissible
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
              text="Closable (Esc / click outside)"
              name="./dismissible"
              value="{Boolean}true"/>
          <overlay
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
              text="Dim overlay"
              name="./overlay"
              value="{Boolean}true"/>
          <showIcon
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
              text="Show header icon"
              name="./showIcon"
              value="{Boolean}false"/>
          <iconName
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
              fieldLabel="Icon name (e.g. info, check, alert)"
              name="./iconName"/>
        </items>
      </appearance>

      <actions
          jcr:primaryType="nt:unstructured"
          jcr:title="Actions"
          sling:resourceType="granite/ui/components/coral/foundation/well">
        <items jcr:primaryType="nt:unstructured">
          <primaryLabel
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
              fieldLabel="Primary Button Label"
              name="./primaryLabel"/>
          <primaryHref
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/pathfield"
              fieldLabel="Primary Link (page/asset)"
              name="./primaryHref"
              rootPath="/content"/>
          <secondaryLabel
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
              fieldLabel="Secondary Button Label"
              name="./secondaryLabel"/>
          <secondaryHref
              jcr:primaryType="nt:unstructured"
              sling:resourceType="granite/ui/components/coral/foundation/form/pathfield"
              fieldLabel="Secondary Link (page/asset)"
              name="./secondaryHref"
              rootPath="/content"/>
        </items>
      </actions>

    </items>
  </content>
</jcr:root>
"""
    write_file(os.path.join(COMPONENT_PATH, "_cq_dialog", ".content.xml"), dialog_xml)

    # 4) HTL
    htl = """<sly data-sly-use.clientlib="/libs/granite/sightly/templates/clientlib.html"
     data-sly-call="{clientlib.css @ categories='xeragotheme.dialog-shadcn'}" />
<sly data-sly-call="{clientlib.js  @ categories='xeragotheme.dialog-shadcn'}" />

<sly data-sly-use.dialogModel="{com.theme.xerago.core.models.DialogModel}" />

<div class="shadcn-dialog" data-dialog
     data-size="${dialogModel.size}"
     data-open-on-load="${dialogModel.openOnLoad}"
     data-dismissible="${dialogModel.dismissible}"
     data-overlay="${dialogModel.overlay}">

  <button class="shadcn-trigger" data-trigger>
    ${dialogModel.triggerText}
  </button>

  <div class="shadcn-overlay" data-overlay-el hidden></div>

  <div class="shadcn-content" role="dialog" aria-modal="true" hidden data-content>
    <header class="shadcn-header">
      <sly data-sly-test="${dialogModel.showIcon}">
        <span class="shadcn-icon" data-icon>${dialogModel.iconName}</span>
      </sly>
      <h3 class="shadcn-title">${dialogModel.title}</h3>
      <button class="shadcn-close" data-close aria-label="Close">×</button>
    </header>

    <div class="shadcn-body">
      <p class="shadcn-description">${dialogModel.description}</p>
    </div>

    <footer class="shadcn-footer">
      <sly data-sly-test="${dialogModel.primaryLabel}">
        <a class="btn btn-primary" href="${dialogModel.primaryHref}">${dialogModel.primaryLabel}</a>
      </sly>
      <sly data-sly-test="${dialogModel.secondaryLabel}">
        <a class="btn btn-secondary" href="${dialogModel.secondaryHref}">${dialogModel.secondaryLabel}</a>
      </sly>
    </footer>
  </div>
</div>
"""
    write_file(os.path.join(COMPONENT_PATH, "dialog-shadcn.html"), htl)

    # 5) Clientlibs folder + category
    clientlibs_content = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:cq="http://www.day.com/jcr/cq/1.0" xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:ClientLibraryFolder"
    allowProxy="{Boolean}true"
    categories="[xeragotheme.dialog-shadcn]"/>"""
    write_file(os.path.join(COMPONENT_PATH, "clientlibs", ".content.xml"), clientlibs_content)

    css_txt = """#base=dialog-shadcn

dialog.css
"""
    write_file(os.path.join(COMPONENT_PATH, "clientlibs", "css.txt"), css_txt)

    js_txt = """#base=dialog-shadcn

dialog.js
"""
    write_file(os.path.join(COMPONENT_PATH, "clientlibs", "js.txt"), js_txt)

    dialog_css = """
/* --- ShadCN-like Dialog --- */
.shadcn-trigger {
  display:inline-flex; align-items:center; justify-content:center;
  padding:.625rem 1rem; border:1px solid #d4d4d8; border-radius:0.5rem;
  font: 500 14px/1.2 system-ui; background:#fff; cursor:pointer;
}
.shadcn-trigger:hover { background:#f6f6f7; }

.shadcn-overlay {
  position:fixed; inset:0; background:rgba(0,0,0,.45);
  backdrop-filter:saturate(120%) blur(1px); z-index:9998;
}

.shadcn-content {
  position:fixed; inset:auto; left:50%; top:50%;
  transform:translate(-50%,-52%); z-index:9999;
  width:clamp(320px, 80vw, 640px);
  background:#fff; color:#111; border-radius:1rem;
  box-shadow:0 20px 60px rgba(0,0,0,.25);
  overflow:hidden; display:flex; flex-direction:column;
}
[data-size="sm"] .shadcn-content { width:360px; }
[data-size="md"] .shadcn-content { width:520px; }
[data-size="lg"] .shadcn-content { width:680px; }
[data-size="xl"] .shadcn-content { width:760px; }

.shadcn-header {
  display:flex; align-items:center; gap:.5rem;
  padding:1rem 1rem 0.5rem 1rem;
}
.shadcn-icon { font-size:18px; opacity:.7; }
.shadcn-title { margin:0; font:600 16px/1.3 system-ui; flex:1; }
.shadcn-close {
  border:0; background:transparent; font-size:20px; cursor:pointer; opacity:.6;
}
.shadcn-close:hover { opacity:1; }

.shadcn-body { padding:0 1rem 1rem 1rem; color:#3f3f46; }
.shadcn-description { margin:0; font: 400 14px/1.5 system-ui; }

.shadcn-footer {
  display:flex; gap:.5rem; justify-content:flex-end;
  padding:.75rem 1rem 1rem 1rem; border-top:1px solid #eee;
}
.btn { display:inline-flex; align-items:center; justify-content:center;
  padding:.55rem .9rem; border-radius:.6rem; text-decoration:none; font:500 14px/1.2 system-ui;
}
.btn-primary { background:#111827; color:#fff; }
.btn-primary:hover { filter:brightness(0.95); }
.btn-secondary { background:#e5e7eb; color:#111; }
.btn-secondary:hover { filter:brightness(0.97); }

@media (max-width: 640px) {
  .shadcn-content { width:90vw; border-radius:.75rem; }
}
""".lstrip("\n")
    write_file(os.path.join(COMPONENT_PATH, "clientlibs", "dialog.css"), dialog_css)

    dialog_js = """
(function () {
  function q(sel, root) { return (root||document).querySelector(sel); }
  function qa(sel, root){ return Array.prototype.slice.call((root||document).querySelectorAll(sel)); }

  qa('[data-dialog]').forEach(function(host){
    var trigger   = q('[data-trigger]', host);
    var content   = q('[data-content]', host);
    var overlayEl = q('[data-overlay-el]', host);
    var closeBtn  = q('[data-close]', host);
    var dismiss   = host.getAttribute('data-dismissible') !== 'false';
    var showOverlay = host.getAttribute('data-overlay') !== 'false';
    var openOnLoad  = host.getAttribute('data-open-on-load') === 'true';

    function open() {
      if (showOverlay) overlayEl.removeAttribute('hidden');
      content.removeAttribute('hidden');
      var focusable = qa('a,button,input,textarea,select,[tabindex]:not([tabindex="-1"])', content);
      if (focusable[0]) focusable[0].focus();
      document.body.style.overflow = 'hidden';
      host.setAttribute('data-open', 'true');
    }

    function close() {
      if (showOverlay) overlayEl.setAttribute('hidden', '');
      content.setAttribute('hidden', '');
      document.body.style.overflow = '';
      host.removeAttribute('data-open');
      if (trigger) trigger.focus();
    }

    if (trigger) trigger.addEventListener('click', open);
    if (closeBtn) closeBtn.addEventListener('click', close);

    if (dismiss) {
      document.addEventListener('keydown', function(e){
        if (host.getAttribute('data-open') === 'true' && e.key === 'Escape') close();
      });
      if (showOverlay && overlayEl) overlayEl.addEventListener('click', close);
      content.addEventListener('click', function(e){
        if (!dismiss) return;
        if (e.target === content && e.clientX === 0 && e.clientY === 0) return;
      });
    }

    if (openOnLoad) {
      window.requestAnimationFrame(open);
    }
  });
})();
""".lstrip("\n")
    write_file(os.path.join(COMPONENT_PATH, "clientlibs", "dialog.js"), dialog_js)

    print("Component created at:", COMPONENT_PATH)
    print("Now run: mvn clean install, then deploy the all package to AEM.")
    print("Finally, allow the component in the page template policy before dragging.")

if __name__ == "__main__":
    main()
