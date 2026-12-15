require_relative "lib/crawlora/pinedrama/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-pinedrama"
  spec.version = Crawlora::Pinedrama::VERSION
  spec.summary = "PineDrama API client for Crawlora (6 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PineDrama API. Access short-drama browsing, filters, recent releases, title details, and scenes. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-pinedrama", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
