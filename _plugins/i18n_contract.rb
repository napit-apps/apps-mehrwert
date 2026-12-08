# Refuse silent German fallback: both language trees must be complete.
require 'yaml'
module AppsTranslations
  def self.shape(value)
    case value
    when Hash then value.transform_values { |v| shape(v) }
    when Array then value.map { |v| shape(v) }
    else value.class.name
    end
  end
end
Jekyll::Hooks.register :site, :after_init do |site|
  languages = site.config.fetch('languages')
  trees = languages.map { |lang| YAML.load_file(File.join(site.source, '_i18n', "#{lang}.yml")) }
  unless trees.map { |tree| AppsTranslations.shape(tree) }.uniq.size == 1
    raise Jekyll::Errors::FatalException, 'DE/EN translation keys, types or array lengths differ.'
  end
end
