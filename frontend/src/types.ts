export type Issue={code:string;severity:'ERROR'|'WARN';target:string;message:string};
export type Bay={bay_id:string;run_id:string;x_mm:number;y_mm:number;width_mm:number;depth_mm:number;levels:number;load_per_level_kg:number;manufacturer_id:string;series_id:string;component_sku:string;catalog_version:string};
export type Project={project_id:string;revision:string;hall:{width_mm:number;height_mm:number};bays:Bay[];obstacles:{id:string;kind:string;x_mm:number;y_mm:number;w_mm:number;h_mm:number}[];issues:Issue[];gate:{allowed:boolean;watermark:string|null;blocking_reasons:string[]}};
