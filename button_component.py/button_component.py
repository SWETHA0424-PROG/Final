import os
import zipfile
import json
from datetime import datetime
import xml.etree.ElementTree as ET
from xml.dom import minidom

class AEMButtonComponentGenerator:
    def __init__(self, package_name="custom-button-component", version="1.0.0"):
        self.package_name = package_name
        self.version = version
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.base_dir = f"{package_name}_{self.timestamp}"
        
    def create_directory_structure(self):
        """Create the AEM package directory structure"""
        directories = [
            f"{self.base_dir}/META-INF",
            f"{self.base_dir}/META-INF/vault",
            f"{self.base_dir}/jcr_root",
            f"{self.base_dir}/jcr_root/apps",
            f"{self.base_dir}/jcr_root/apps/custom",
            f"{self.base_dir}/jcr_root/apps/custom/components",
            f"{self.base_dir}/jcr_root/apps/custom/components/button",
            f"{self.base_dir}/jcr_root/apps/custom/clientlibs",
            f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button",
            f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/css",
            f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/js",
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            
        print(f"Created directory structure: {self.base_dir}")
    
    def create_vault_properties(self):
        """Create vault properties file"""
        properties_content = f"""#Vault properties
#Created by AEM Button Component Generator
packageFormatVersion=2
group=custom
name={self.package_name}
version={self.version}
packageType=application
buildCount=1
"""
        
        with open(f"{self.base_dir}/META-INF/vault/properties.xml", "w") as f:
            f.write(f"""<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE properties SYSTEM "http://java.sun.com/dtd/properties.dtd">
<properties>
    <entry key="packageFormatVersion">2</entry>
    <entry key="group">custom</entry>
    <entry key="name">{self.package_name}</entry>
    <entry key="version">{self.version}</entry>
    <entry key="packageType">application</entry>
    <entry key="buildCount">1</entry>
    <entry key="created">{datetime.now().isoformat()}</entry>
    <entry key="createdBy">AEM Button Component Generator</entry>
    <entry key="description">Custom Button Component with ShadCN styling</entry>
</properties>""")
    
    def create_filter_xml(self):
        """Create filter.xml for the package"""
        filter_content = """<?xml version="1.0" encoding="UTF-8"?>
<workspaceFilter version="1.0">
    <filter root="/apps/custom/components/button"/>
    <filter root="/apps/custom/clientlibs/button"/>
</workspaceFilter>"""
        
        with open(f"{self.base_dir}/META-INF/vault/filter.xml", "w") as f:
            f.write(filter_content)
    
    def create_component_definition(self):
        """Create the component definition (.content.xml)"""
        content_xml = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
    xmlns:cq="http://www.day.com/jcr/cq/1.0"
    xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:Component"
    jcr:title="Custom Button"
    jcr:description="A customizable button component with ShadCN styling"
    componentGroup="Custom Components"
    sling:resourceSuperType="core/wcm/components/commons/v1/templates/item/v1/item"/>"""
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/components/button/.content.xml", "w") as f:
            f.write(content_xml)
    
    def create_dialog_xml(self):
        """Create the dialog configuration for the component"""
        dialog_xml = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:sling="http://sling.apache.org/jcr/sling/1.0"
    xmlns:granite="http://www.adobe.com/jcr/granite/1.0"
    xmlns:cq="http://www.day.com/jcr/cq/1.0"
    xmlns:jcr="http://www.jcp.org/jcr/1.0"
    xmlns:nt="http://www.jcp.org/jcr/nt/1.0"
    jcr:primaryType="nt:unstructured"
    jcr:title="Button Properties"
    sling:resourceType="cq/gui/components/authoring/dialog">
    <content
        jcr:primaryType="nt:unstructured"
        sling:resourceType="granite/ui/components/coral/foundation/container">
        <items jcr:primaryType="nt:unstructured">
            <tabs
                jcr:primaryType="nt:unstructured"
                sling:resourceType="granite/ui/components/coral/foundation/tabs"
                maximized="{Boolean}true">
                <items jcr:primaryType="nt:unstructured">
                    <properties
                        jcr:primaryType="nt:unstructured"
                        jcr:title="Properties"
                        sling:resourceType="granite/ui/components/coral/foundation/container"
                        margin="{Boolean}true">
                        <items jcr:primaryType="nt:unstructured">
                            <columns
                                jcr:primaryType="nt:unstructured"
                                sling:resourceType="granite/ui/components/coral/foundation/fixedcolumns"
                                margin="{Boolean}true">
                                <items jcr:primaryType="nt:unstructured">
                                    <column
                                        jcr:primaryType="nt:unstructured"
                                        sling:resourceType="granite/ui/components/coral/foundation/container">
                                        <items jcr:primaryType="nt:unstructured">
                                            <text
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                                                fieldDescription="Enter the button text"
                                                fieldLabel="Button Text"
                                                name="./text"
                                                required="{Boolean}true"/>
                                            <link
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/pathfield"
                                                fieldDescription="Enter the link URL or select a page"
                                                fieldLabel="Link"
                                                name="./link"
                                                rootPath="/content"/>
                                            <variant
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/select"
                                                fieldDescription="Select button variant"
                                                fieldLabel="Button Variant"
                                                name="./variant">
                                                <items jcr:primaryType="nt:unstructured">
                                                    <default
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Default"
                                                        value="default"/>
                                                    <primary
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Primary"
                                                        value="primary"/>
                                                    <secondary
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Secondary"
                                                        value="secondary"/>
                                                    <outline
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Outline"
                                                        value="outline"/>
                                                </items>
                                            </variant>
                                            <size
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/select"
                                                fieldDescription="Select button size"
                                                fieldLabel="Button Size"
                                                name="./size">
                                                <items jcr:primaryType="nt:unstructured">
                                                    <small
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Small"
                                                        value="sm"/>
                                                    <medium
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Medium"
                                                        value="md"/>
                                                    <large
                                                        jcr:primaryType="nt:unstructured"
                                                        text="Large"
                                                        value="lg"/>
                                                </items>
                                            </size>
                                            <openInNewTab
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/checkbox"
                                                fieldDescription="Check to open link in a new tab"
                                                fieldLabel="Open in New Tab"
                                                name="./openInNewTab"
                                                text="Open link in new tab"
                                                value="{Boolean}true"/>
                                            <icon
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                                                fieldDescription="Enter icon class (e.g., fa fa-home)"
                                                fieldLabel="Icon Class"
                                                name="./icon"/>
                                            <id
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                                                fieldDescription="Enter unique ID for the button"
                                                fieldLabel="ID"
                                                name="./id"/>
                                        </items>
                                    </column>
                                </items>
                            </columns>
                        </items>
                    </properties>
                    <accessibility
                        jcr:primaryType="nt:unstructured"
                        jcr:title="Accessibility"
                        sling:resourceType="granite/ui/components/coral/foundation/container"
                        margin="{Boolean}true">
                        <items jcr:primaryType="nt:unstructured">
                            <columns
                                jcr:primaryType="nt:unstructured"
                                sling:resourceType="granite/ui/components/coral/foundation/fixedcolumns"
                                margin="{Boolean}true">
                                <items jcr:primaryType="nt:unstructured">
                                    <column
                                        jcr:primaryType="nt:unstructured"
                                        sling:resourceType="granite/ui/components/coral/foundation/container">
                                        <items jcr:primaryType="nt:unstructured">
                                            <ariaLabel
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                                                fieldDescription="Accessible label for screen readers"
                                                fieldLabel="Aria Label"
                                                name="./ariaLabel"/>
                                            <title
                                                jcr:primaryType="nt:unstructured"
                                                sling:resourceType="granite/ui/components/coral/foundation/form/textfield"
                                                fieldDescription="Title attribute for tooltip"
                                                fieldLabel="Title"
                                                name="./title"/>
                                        </items>
                                    </column>
                                </items>
                            </columns>
                        </items>
                    </accessibility>
                </items>
            </tabs>
        </items>
    </content>
</jcr:root>"""
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/components/button/_cq_dialog/.content.xml", "w") as f:
            f.write(dialog_xml)
    
    def create_htl_template(self):
        """Create the HTL template for the component"""
        htl_content = '''<!--
Custom Button Component
Renders a customizable button with ShadCN-like styling
-->
<div data-sly-use.properties="com.adobe.cq.wcm.core.components.models.Component"
     data-sly-use.templates="core/wcm/components/commons/v1/templates.html"
     data-sly-test.hasContent="${properties.text}"
     class="custom-button-wrapper">
    
    <!-- Button Element -->
    <sly data-sly-test="${properties.link}">
        <a href="${properties.link @ context='uri'}"
           class="custom-button custom-button--${properties.variant || 'default'} custom-button--${properties.size || 'md'}"
           id="${properties.id}"
           title="${properties.title}"
           aria-label="${properties.ariaLabel || properties.text}"
           target="${properties.openInNewTab ? '_blank' : '_self'}"
           rel="${properties.openInNewTab ? 'noopener noreferrer' : ''}">
            <sly data-sly-test="${properties.icon}">
                <i class="${properties.icon}" aria-hidden="true"></i>
            </sly>
            <span>${properties.text}</span>
        </a>
    </sly>
    
    <!-- Button without link (for form submissions, etc.) -->
    <sly data-sly-test="${!properties.link}">
        <button type="button"
                class="custom-button custom-button--${properties.variant || 'default'} custom-button--${properties.size || 'md'}"
                id="${properties.id}"
                title="${properties.title}"
                aria-label="${properties.ariaLabel || properties.text}">
            <sly data-sly-test="${properties.icon}">
                <i class="${properties.icon}" aria-hidden="true"></i>
            </sly>
            <span>${properties.text}</span>
        </button>
    </sly>
</div>

<!-- Placeholder for authoring mode -->
<sly data-sly-test="${!hasContent}" data-sly-call="${templates.placeholder @ isEmpty=true, classAppend='custom-button-placeholder'}"></sly>'''
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/components/button/button.html", "w") as f:
            f.write(htl_content)
    
    def create_clientlib_definition(self):
        """Create clientlib definition"""
        clientlib_xml = """<?xml version="1.0" encoding="UTF-8"?>
<jcr:root xmlns:cq="http://www.day.com/jcr/cq/1.0"
    xmlns:jcr="http://www.jcp.org/jcr/1.0"
    jcr:primaryType="cq:ClientLibraryFolder"
    categories="[custom.button]"
    dependencies="[granite.jquery]"
    embed="[custom.button.css,custom.button.js]"/>"""
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/.content.xml", "w") as f:
            f.write(clientlib_xml)
    
    def create_css_styles(self):
        """Create ShadCN-inspired CSS styles"""
        css_content = '''/* Custom Button Component - ShadCN inspired styles */
.custom-button-wrapper {
  display: inline-block;
}

.custom-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  white-space: nowrap;
  border-radius: 0.375rem;
  font-size: 0.875rem;
  font-weight: 500;
  line-height: 1.25rem;
  transition: all 0.2s ease-in-out;
  cursor: pointer;
  text-decoration: none;
  border: 1px solid transparent;
  gap: 0.5rem;
  font-family: inherit;
  outline: none;
  position: relative;
  overflow: hidden;
}

.custom-button:focus-visible {
  outline: 2px solid;
  outline-color: hsl(210, 100%, 50%);
  outline-offset: 2px;
}

.custom-button:disabled {
  pointer-events: none;
  opacity: 0.5;
}

/* Size variants */
.custom-button--sm {
  height: 2.25rem;
  padding: 0 0.75rem;
  font-size: 0.8125rem;
  border-radius: 0.25rem;
}

.custom-button--md {
  height: 2.5rem;
  padding: 0 1rem;
  font-size: 0.875rem;
}

.custom-button--lg {
  height: 2.75rem;
  padding: 0 2rem;
  font-size: 1rem;
}

/* Default variant */
.custom-button--default {
  background-color: hsl(0, 0%, 100%);
  color: hsl(222.2, 84%, 4.9%);
  border-color: hsl(214.3, 31.8%, 91.4%);
  box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
}

.custom-button--default:hover {
  background-color: hsl(210, 40%, 98%);
  border-color: hsl(214.3, 31.8%, 85%);
}

.custom-button--default:active {
  background-color: hsl(210, 40%, 95%);
  transform: translateY(0.5px);
}

/* Primary variant */
.custom-button--primary {
  background-color: hsl(222.2, 47.4%, 11.2%);
  color: hsl(210, 40%, 98%);
  border-color: hsl(222.2, 47.4%, 11.2%);
}

.custom-button--primary:hover {
  background-color: hsl(222.2, 47.4%, 15%);
  border-color: hsl(222.2, 47.4%, 15%);
}

.custom-button--primary:active {
  background-color: hsl(222.2, 47.4%, 8%);
  transform: translateY(0.5px);
}

/* Secondary variant */
.custom-button--secondary {
  background-color: hsl(210, 40%, 96%);
  color: hsl(222.2, 84%, 4.9%);
  border-color: hsl(214.3, 31.8%, 91.4%);
}

.custom-button--secondary:hover {
  background-color: hsl(210, 40%, 92%);
  border-color: hsl(214.3, 31.8%, 85%);
}

.custom-button--secondary:active {
  background-color: hsl(210, 40%, 88%);
  transform: translateY(0.5px);
}

/* Outline variant */
.custom-button--outline {
  background-color: transparent;
  color: hsl(222.2, 84%, 4.9%);
  border-color: hsl(214.3, 31.8%, 85%);
}

.custom-button--outline:hover {
  background-color: hsl(210, 40%, 98%);
  border-color: hsl(214.3, 31.8%, 75%);
}

.custom-button--outline:active {
  background-color: hsl(210, 40%, 95%);
  transform: translateY(0.5px);
}

/* Icon styles */
.custom-button i {
  font-size: 1em;
}

/* Authoring placeholder */
.custom-button-placeholder {
  min-height: 2.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px dashed #ccc;
  border-radius: 0.375rem;
  padding: 1rem;
  color: #666;
  font-style: italic;
  background-color: #f9f9f9;
}

.custom-button-placeholder::before {
  content: "Configure Button Component";
}

/* Responsive design */
@media (max-width: 768px) {
  .custom-button {
    min-width: 44px;
    min-height: 44px;
  }
  
  .custom-button--sm {
    height: 2.5rem;
    padding: 0 1rem;
  }
}

/* Animation effects */
.custom-button::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background-color: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  transform: translate(-50%, -50%);
  transition: width 0.3s ease, height 0.3s ease;
  pointer-events: none;
}

.custom-button:active::before {
  width: 100%;
  height: 100%;
}

/* High contrast mode support */
@media (prefers-contrast: high) {
  .custom-button {
    border-width: 2px;
  }
  
  .custom-button--primary {
    border-color: currentColor;
  }
}

/* Dark mode support */
@media (prefers-color-scheme: dark) {
  .custom-button--default {
    background-color: hsl(222.2, 84%, 4.9%);
    color: hsl(210, 40%, 98%);
    border-color: hsl(217.2, 32.6%, 17.5%);
  }
  
  .custom-button--default:hover {
    background-color: hsl(217.2, 32.6%, 17.5%);
  }
  
  .custom-button--secondary {
    background-color: hsl(217.2, 32.6%, 17.5%);
    color: hsl(210, 40%, 98%);
    border-color: hsl(217.2, 32.6%, 17.5%);
  }
  
  .custom-button--outline {
    color: hsl(210, 40%, 98%);
    border-color: hsl(217.2, 32.6%, 17.5%);
  }
  
  .custom-button-placeholder {
    background-color: hsl(222.2, 84%, 4.9%);
    color: hsl(210, 40%, 80%);
    border-color: hsl(217.2, 32.6%, 17.5%);
  }
}'''
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/css/button.css", "w") as f:
            f.write(css_content)
    
    def create_javascript(self):
        """Create JavaScript for enhanced functionality"""
        js_content = '''/**
 * Custom Button Component JavaScript
 * Adds enhanced functionality and analytics tracking
 */
(function($, document) {
    'use strict';
    
    var BUTTON_SELECTOR = '.custom-button';
    
    // Initialize button functionality
    function initializeButtons() {
        $(BUTTON_SELECTOR).each(function() {
            var $button = $(this);
            
            // Add ripple effect
            addRippleEffect($button);
            
            // Track button clicks
            trackButtonClicks($button);
            
            // Handle keyboard navigation
            handleKeyboardNavigation($button);
        });
    }
    
    // Add ripple effect on click
    function addRippleEffect($button) {
        $button.on('click', function(e) {
            var $this = $(this);
            var pos = $this.offset();
            var $ripple = $('<span class="ripple"></span>');
            
            $ripple.css({
                position: 'absolute',
                borderRadius: '50%',
                background: 'rgba(255, 255, 255, 0.6)',
                transform: 'scale(0)',
                animation: 'ripple 0.6s linear',
                left: e.pageX - pos.left - 10,
                top: e.pageY - pos.top - 10,
                width: 20,
                height: 20,
                pointerEvents: 'none'
            });
            
            $this.append($ripple);
            
            setTimeout(function() {
                $ripple.remove();
            }, 600);
        });
    }
    
    // Track button clicks for analytics
    function trackButtonClicks($button) {
        $button.on('click', function() {
            var buttonText = $(this).find('span').text() || $(this).text();
            var buttonId = $(this).attr('id') || 'unknown';
            var buttonVariant = getButtonVariant($(this));
            
            // Send analytics event (customize as needed)
            if (window.digitalData && window.digitalData.events) {
                window.digitalData.events.push({
                    eventType: 'button_click',
                    buttonText: buttonText,
                    buttonId: buttonId,
                    buttonVariant: buttonVariant,
                    timestamp: new Date().toISOString()
                });
            }
            
            // Console log for debugging
            console.log('Button clicked:', {
                text: buttonText,
                id: buttonId,
                variant: buttonVariant
            });
        });
    }
    
    // Get button variant from class
    function getButtonVariant($button) {
        var classes = $button.attr('class').split(' ');
        for (var i = 0; i < classes.length; i++) {
            if (classes[i].startsWith('custom-button--')) {
                return classes[i].replace('custom-button--', '');
            }
        }
        return 'default';
    }
    
    // Handle keyboard navigation
    function handleKeyboardNavigation($button) {
        $button.on('keydown', function(e) {
            // Enter or Space key
            if (e.which === 13 || e.which === 32) {
                e.preventDefault();
                $(this).trigger('click');
            }
        });
    }
    
    // Add CSS for ripple animation
    function addRippleStyles() {
        if (!document.getElementById('button-ripple-styles')) {
            var style = document.createElement('style');
            style.id = 'button-ripple-styles';
            style.textContent = `
                @keyframes ripple {
                    to {
                        transform: scale(4);
                        opacity: 0;
                    }
                }
                .custom-button {
                    overflow: hidden;
                    position: relative;
                }
            `;
            document.head.appendChild(style);
        }
    }
    
    // Initialize on DOM ready
    $(document).ready(function() {
        addRippleStyles();
        initializeButtons();
        
        // Re-initialize for dynamically added buttons
        $(document).on('DOMNodeInserted', function(e) {
            if ($(e.target).is(BUTTON_SELECTOR) || $(e.target).find(BUTTON_SELECTOR).length > 0) {
                setTimeout(initializeButtons, 100);
            }
        });
    });
    
})(jQuery, document);'''
        
        with open(f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/js/button.js", "w") as f:
            f.write(js_content)
    
    def create_js_txt(self):
        """Create js.txt for clientlib"""
        with open(f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/js.txt", "w") as f:
            f.write("button.js")
    
    def create_css_txt(self):
        """Create css.txt for clientlib"""
        with open(f"{self.base_dir}/jcr_root/apps/custom/clientlibs/button/css.txt", "w") as f:
            f.write("button.css")
    
    def create_package_zip(self):
        """Create the final AEM package zip file"""
        zip_filename = f"{self.package_name}-{self.version}.zip"
        
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(self.base_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, self.base_dir)
                    zipf.write(file_path, arcname)
        
        print(f"Created AEM package: {zip_filename}")
        return zip_filename
    
    def cleanup_temp_directory(self):
        """Clean up temporary directory"""
        import shutil
        if os.path.exists(self.base_dir):
            shutil.rmtree(self.base_dir)
            print(f"Cleaned up temporary directory: {self.base_dir}")
    
    def generate_package(self):
        """Generate the complete AEM package"""
        try:
            print("Starting AEM Button Component Package Generation...")
            self.create_directory_structure()
            self.create_vault_properties()
            self.create_filter_xml()
            self.create_component_definition()
            os.makedirs(f"{self.base_dir}/jcr_root/apps/custom/components/button/_cq_dialog", exist_ok=True)
            self.create_dialog_xml()
            self.create_htl_template()
            self.create_clientlib_definition()
            self.create_css_styles()
            self.create_javascript()
            self.create_css_txt()
            self.create_js_txt()
            zip_file = self.create_package_zip()
            self.cleanup_temp_directory()
            
            print(f"\n✅ SUCCESS! AEM Button Component Package created successfully!")
            print(f"📦 Package file: {zip_file}")
            print(f"🎯 Component path: /apps/custom/components/button")
            print(f"📚 Clientlib category: custom.button")
            
            print("\n📋 Installation Instructions:")
            print("1. Upload the ZIP file to AEM Package Manager")
            print("2. Install the package")
            print("3. The component will appear in 'Custom Components' group")
            print("4. Add clientlib 'custom.button' to your page template")
            print("5. Component is ready to use in authoring!")
            
            return zip_file
            
        except Exception as e:
            print(f"❌ Error generating package: {str(e)}")
            import traceback
            traceback.print_exc()
            return None


def main():
    """Main function to run the AEM package generator"""
    print("🚀 AEM Button Component Package Generator")
    print("=" * 50)
    generator = AEMButtonComponentGenerator(
        package_name="custom-button-component",
        version="1.0.0"
    )
    
    # Generate the package
    package_file = generator.generate_package()
    
    if package_file:
        print(f"\n🎉 Package generation completed!")
        print(f"📁 Generated file: {package_file}")
        print(f"📏 File size: {os.path.getsize(package_file) / 1024:.2f} KB")
        
        print("\n🔧 Component Features:")
        print("• ✅ Configurable button text and link")
        print("• ✅ Multiple variants (Default, Primary, Secondary, Outline)")
        print("• ✅ Size options (Small, Medium, Large)")
        print("• ✅ Open in new tab option")
        print("• ✅ Icon support")
        print("• ✅ Accessibility features")
        print("• ✅ ShadCN-inspired modern styling")
        print("• ✅ Responsive design")
        print("• ✅ Dark mode support")
        print("• ✅ Ripple click effects")
        print("• ✅ Analytics tracking ready")
        
        print("\n📝 Usage in AEM:")
        print("1. Component Group: 'Custom Components'")
        print("2. Component Title: 'Custom Button'")
        print("3. Authoring Dialog: Configure text, link, variant, size, etc.")
        print("4. Preview: Button appears with selected styling")
        print("5. Publish: Fully functional button with all features")
        
        return True
    else:
        print("\n❌ Package generation failed!")
        return False

# 
def create_installation_guide():
    """Create a detailed installation guide"""
    guide_content = """# AEM Custom Button Component - Installation Guide

## Overview
This package contains a custom button component with ShadCN-inspired styling for Adobe Experience Manager (AEM).

## Package Contents
- `/apps/custom/components/button/` - Component definition and templates
- `/apps/custom/clientlibs/button/` - CSS and JavaScript assets
- Dialog configuration for authoring
- HTL template for rendering

## Installation Steps ##

----1. Upload Package----
1. Access AEM Package Manager: `http://localhost:4502/crx/packmgr/index.jsp`
2. Click "Upload Package"
3. Select the generated ZIP file
4. Click "Upload"

----2. Install Package----
1. Find the uploaded package in the list
2. Click "Install" button
3. Wait for installation to complete
4. Verify installation was successful

----3. Configure Page Template-----
Add the clientlib to your page template or page policy:
```html
<sly data-sly-use.clientLib="/libs/granite/sightly/templates/clientlib.html">
    <sly data-sly-call="${clientLib.css @ categories='custom.button'}"/>
    <sly data-sly-call="${clientLib.js @ categories='custom.button'}"/>
</sly>
```

----4. Test Component----
1. Open page editor
2. Look for "Custom Button" in "Custom Components" group
3. Drag and drop onto page
4. Configure in dialog
5. Preview the result

## Component Configuration##

#Properties Tab
- **Button Text**: The text displayed on the button (required)
- **Link**: URL or page path for the button link
- **Button Variant**: Default, Primary, Secondary, or Outline
- **Button Size**: Small, Medium, or Large
- **Open in New Tab**: Checkbox to open links in new tab
- **Icon Class**: CSS class for icons
- **ID**: Unique identifier for the button

### Accessibility Tab
- **Aria Label**: Screen reader accessible label
- **Title**: Tooltip text for the button

## Styling
The component includes modern ShadCN-inspired styling with:
- Smooth transitions and hover effects
- Responsive design
- Dark mode support
- High contrast mode compatibility
- Focus indicators for accessibility

## JavaScript Features
- Ripple click effects
- Analytics tracking hooks
- Keyboard navigation support
- Dynamic initialization for SPA compatibility

## Troubleshooting

### Component Not Visible
- Verify package installation completed successfully
- Check that clientlib is included in page template
- Ensure component group permissions are correct

### Styling Issues
- Confirm CSS clientlib is loading
- Check for CSS conflicts with existing styles
- Verify browser compatibility

### JavaScript Not Working
- Ensure jQuery is available on the page
- Check browser console for JavaScript errors
- Verify JS clientlib is included after CSS

## Support
For issues or customizations, check the component code in:
- `/apps/custom/components/button/button.html` - HTL template
- `/apps/custom/clientlibs/button/css/button.css` - Styles
- `/apps/custom/clientlibs/button/js/button.js` - JavaScript

## Version: 1.0.0
## Created: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """
"""
    
    with open("AEM_Button_Installation_Guide.md", "w") as f:
        f.write(guide_content)
    
    print("📖 Created installation guide: AEM_Button_Installation_Guide.md")

if __name__ == "__main__":
    success = main()
    
    if success:
        #If it's success create installation guides
        create_installation_guide()
        
        print("\n" + "=" * 50)
        print("🏁 All done! Your AEM Button Component package is ready.")
        print("📤 Upload the ZIP file to AEM Package Manager to install.")
        print("📖 Check the installation guide for detailed instructions.")
    else:
        print("\n" + "=" * 50)
        print("💥 Something went wrong. Please check the error messages above.")
