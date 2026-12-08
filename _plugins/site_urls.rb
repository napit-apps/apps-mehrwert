# Shared URL conventions from mehrwert.tech; no blog routing needed here.
module AppsUrls
  def localized_url(value)
    path = value.to_s
    return path unless path.start_with?("/") && !path.start_with?("//")
    @context.registers[:site].config['baseurl'].to_s + path
  end

  def asset_url(value)
    path = value.to_s
    return path unless path.start_with?("/") && !path.start_with?("//")
    @context.registers[:site].config['baseurl_root'].to_s + path
  end
end
Liquid::Template.register_filter(AppsUrls)
Jekyll::Hooks.register :site, :pre_render do |site|
  site.filter_cache.delete(:absolute_url)
  site.filter_cache.delete(:relative_url)
end
# The language plugin excludes static assets, but compiled SCSS is a page.
Jekyll::Hooks.register :site, :pre_render do |site|
  if site.config['lang'] != site.config['default_lang']
    site.pages.reject! { |page| page.path.start_with?('assets/') }
  end
end
