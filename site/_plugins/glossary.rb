# Renders one term group of the repository's GLOSSARY.md as a definition list, so
# the site glossary and the domain glossary the skills and agents read share a
# single source of truth.
#
# Usage in a page:  {% glossary Discovery %}
#
# GLOSSARY.md lives at the repository root, outside the Jekyll source, so it is
# read relative to site.source. `jekyll serve` does not watch it: restart the
# server after editing terms.
require "cgi/escape"
require "set"

module Glossary
  GLOSSARY_FILE = "../GLOSSARY.md"

  Term = Struct.new(:name, :definition, :avoid)

  def self.parse_group(markdown, group)
    lines = markdown.lines.map(&:rstrip)
    start = lines.index { |line| line.strip == "### #{group}" }
    raise ArgumentError, "glossary: group '#{group}' not found in GLOSSARY.md" unless start

    body = lines[(start + 1)..].take_while { |line| !line.start_with?("## ", "### ") }
    terms = []
    body.each do |line|
      next if line.strip.empty?

      if (match = line.match(/\A\*\*(.+?)\*\*:\s*(.*)\z/))
        terms << Term.new(match[1], +match[2], nil)
        next
      end
      raise ArgumentError, "glossary: text before the first term in group '#{group}': #{line}" unless terms.last

      if (match = line.match(/\A_Avoid_:\s*(.+)\z/))
        terms.last.avoid = match[1]
      else
        terms.last.definition << " " unless terms.last.definition.empty?
        terms.last.definition << line.strip
      end
    end
    raise ArgumentError, "glossary: group '#{group}' has no terms" if terms.empty?

    terms
  end

  def self.slug(name)
    name.downcase.gsub(/[^\p{L}\p{N}]+/, "-").gsub(/\A-|-\z/, "")
  end

  # Renders Markdown with the site's own converter (GFM and the site's kramdown
  # settings) and returns the inner HTML of the single paragraph it produces.
  def self.inline(site, text)
    html = site.find_converter_instance(Jekyll::Converters::Markdown).convert(text).strip
    match = html.match(%r{\A<p>(.*)</p>\z}m)
    raise ArgumentError, "glossary: '#{text}' must render as a single paragraph" if match.nil? || match[1].include?("<p>")

    match[1]
  end

  class Tag < Liquid::Tag
    def initialize(tag_name, markup, tokens)
      super
      @group = markup.strip
    end

    def render(context)
      site = context.registers[:site]
      path = File.expand_path(GLOSSARY_FILE, site.source)
      terms = Glossary.parse_group(File.read(path), @group)

      # Ids already taken on the page: its Markdown headings (outside fenced code,
      # explicit {#id} wins) and the terms of earlier glossary tags on the page.
      used = context.registers[:glossary_ids] ||= begin
        in_fence = false
        context.registers[:page]&.[]("content").to_s.lines.filter_map do |line|
          in_fence = !in_fence if line.match?(/\A\s*(```|~~~)/)
          heading = line[/\A#+\s+(.+)/, 1] unless in_fence
          next unless heading

          heading[/\{#([^}\s]+)\}\s*\z/, 1] || Glossary.slug(heading.sub(/\s*\{[^}]*\}\s*\z/, ""))
        end.to_set
      end

      items = terms.map do |term|
        id = Glossary.slug(term.name)
        raise ArgumentError, "glossary: term '#{term.name}' has an empty or duplicate anchor id '#{id}'" if id.empty? || !used.add?(id)

        avoid = term.avoid ? %(\n  <p class="text-grey-dk-000 fs-2">Avoid: #{Glossary.inline(site, term.avoid)}</p>) : ""
        <<~HTML.chomp
          <dt id="#{CGI.escapeHTML(id)}">#{Glossary.inline(site, term.name)}</dt>
          <dd>
            <p>#{Glossary.inline(site, term.definition)}</p>#{avoid}
          </dd>
        HTML
      end
      %(<dl class="glossary">\n#{items.join("\n")}\n</dl>)
    end
  end
end

Liquid::Template.register_tag("glossary", Glossary::Tag)
