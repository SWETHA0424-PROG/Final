package com.theme.xerago.core.models;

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
