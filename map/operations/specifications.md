<!-- Generated file — do not edit; regenerated with the SDK. -->

# Specifications — operations

Accessor: `client.specifications` · Source: `carsxe/apis/specifications.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.specifications.get_international_vin_decoder

- **Route**: `GET /v1/international-vin-decoder`
- **Auth**: `api_key_query` OR `x402_payment`, optional — sent without a credential when none is configured
- **Signature**: `def get_international_vin_decoder(vin: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vin`
- **Params**: `vin` — query
- **Returns (parsed)**: `V1InternationalVinDecoderResponse`
- **Returns (raw)**: `ApiResult[V1InternationalVinDecoderResponse, GetInternationalVinDecoderErrorBody]`
- **Error**: `GetInternationalVinDecoderErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 500] · `UsageLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1InternationalVinDecoderResponse` | `carsxe/models/v1_international_vin_decoder_response.py` |
| `GetInternationalVinDecoderErrorBody` | `carsxe/errors/get_international_vin_decoder_error.py` |
| `Error` | `carsxe/models/error.py` |
| `UsageLimitError` | `carsxe/models/usage_limit_error.py` |

### client.specifications.get_vehicle_specs

- **Route**: `GET /specs`
- **Auth**: `api_key_query` OR `x402_payment`, optional — sent without a credential when none is configured
- **Signature**: `def get_vehicle_specs(vin: str, *, format_: FormatVariantJgsrfiOrStr | None = None, deepdata: DeepdataGetVehicleSpecsOrStr | None = None, disable_int_vin_decoding: DisableIntVinDecodingGetVehicleSpecsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vin`
- **Params**: `vin` — query · `format_` — query `format` · `deepdata` — query · `disable_int_vin_decoding` — query `disableIntVINDecoding`
- **Returns (parsed)**: `SpecsResponse`
- **Returns (raw)**: `ApiResult[SpecsResponse, GetVehicleSpecsErrorBody]`
- **Error**: `GetVehicleSpecsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 500] · `UsageLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatVariantJgsrfiOrStr` | `carsxe/models/enums/format_variant_jgsrfi.py` |
| `DeepdataGetVehicleSpecsOrStr` | `carsxe/models/enums/deepdata_get_vehicle_specs.py` |
| `DisableIntVinDecodingGetVehicleSpecsOrStr` | `carsxe/models/enums/disable_int_vin_decoding_get_vehicle_specs.py` |
| `SpecsResponse` | `carsxe/models/specs_response.py` |
| `GetVehicleSpecsErrorBody` | `carsxe/errors/get_vehicle_specs_error.py` |
| `Error` | `carsxe/models/error.py` |
| `UsageLimitError` | `carsxe/models/usage_limit_error.py` |

