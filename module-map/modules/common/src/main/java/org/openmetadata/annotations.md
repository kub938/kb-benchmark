# common/src/main/java/org/openmetadata/annotations

JSON 스키마에서 생성되는 Java 클래스에 Deprecated, ExposedField, MaskedField, PasswordField 어노테이션을 붙이는 코드 생성 도구와 Jackson 인트로스펙터.

## DeprecatedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java

## ExposedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ ExposedField.java

## ExposedField.java
- 이 파일을 씀 (3): common/src/main/java/org/openmetadata/annotations/ ExposedAnnotator.java, OnlyExposedFieldAnnotationIntrospector.java; common/src/main/java/org/openmetadata/annotations/utils/ AnnotationChecker.java

## IgnoreMaskedFieldAnnotationIntrospector.java
- 이 파일을 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ MaskedField.java

## MaskedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ MaskedField.java

## MaskedField.java
- 이 파일을 씀 (3): common/src/main/java/org/openmetadata/annotations/ IgnoreMaskedFieldAnnotationIntrospector.java, MaskedAnnotator.java; service:secrets/masker/ MaskedFields.java

## OnlyExposedFieldAnnotationIntrospector.java
- 이 파일을 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ ExposedField.java

## OpenMetadataAnnotator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/annotations/ DeprecatedAnnotator.java, ExposedAnnotator.java, MaskedAnnotator.java, PasswordAnnotator.java

## PasswordAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ PasswordField.java

## PasswordField.java
- 이 파일을 씀 (8): common/src/main/java/org/openmetadata/annotations/ PasswordAnnotator.java; service:config/source/ SettingsSecrets.java; service:secrets/ PasswordFieldWalker.java, SecretsManager.java; service:secrets/converter/ UnmatchedOptions.java; service:secrets/masker/ ConnectionSecretsGuard.java, PasswordEntityMasker.java, WorkflowDefinitionMasker.java
