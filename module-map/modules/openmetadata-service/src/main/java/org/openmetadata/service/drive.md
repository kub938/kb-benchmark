# openmetadata-service/src/main/java/org/openmetadata/service/drive

컨텍스트 파일에서 텍스트를 뽑는다. ContextFileTextExtractor 가 PDF, 스프레드시트, 오피스 문서, 이미지를 읽고 ContextFileExtractionService 가 비동기로 처리한다.

## ContextFileExtractionService.java
- 이 파일을 씀 (1): service:resources/drive/ ContextFileResource.java
- 이 파일이 씀 (10): service:attachments/ AssetService.java, AssetServiceFactory.java; service:drive/ ContextFileTextExtractor.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ ContextFileContentRepository.java, ContextFileRepository.java, AssetRepository.java, EntityRepository.java; service:util/ RequestEntityCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, contextFileContent.json; schema:type/ include.json

## ContextFileTextExtractor.java
- 이 파일을 씀 (1): service:drive/ ContextFileExtractionService.java
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json
